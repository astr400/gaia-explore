"""Plotly Dash: CMD + Galactic 3D + selection sliders + beat recorder."""

from __future__ import annotations

import plotly.graph_objects as go
from dash import Dash, Input, Output, State, callback, ctx, dcc, html, no_update

from gaia_explore.beats import BeatSnapshot, append_beat
from gaia_explore.coords import MG_PLAIN, subsample
from gaia_explore.data import load_parent, poc_parquet_path
from gaia_explore.filters import (
    BASELINE,
    CUT_COLOR,
    GEOMETRY_COLOR,
    IDENTITY_COLOR,
    PHOTOMETRY_COLOR,
    SliderState,
    active_cut_fields,
    apply_sliders,
    gloss,
)
from gaia_explore.presets import get_preset, preset_options

XYZ_CAP = 12_000
CMD_CAP = 80_000

# Closure cache: last filtered frame (Stage 5 — scale-only path skips refilter).
_FILTER_CACHE: dict = {"state_key": None, "frame": None, "n": 0}


def _state_key(state: SliderState) -> tuple:
    return tuple(state.as_dict().items())


def _slider_state(poe, ruwe, plx, gmax, cerr, bmin, bpmin, bpmax) -> SliderState:
    return SliderState(
        parallax_over_error_min=float(poe),
        ruwe_max=float(ruwe),
        parallax_min_mas=float(plx),
        g_mag_max=float(gmax),
        colour_error_max=float(cerr),
        abs_b_min_deg=float(bmin),
        bp_rp_min=float(bpmin),
        bp_rp_max=float(bpmax),
    )


def _eye_from_relayout(relayout) -> dict | None:
    if not isinstance(relayout, dict):
        return None
    if "scene.camera.eye" in relayout and isinstance(relayout["scene.camera.eye"], dict):
        return relayout["scene.camera.eye"]
    cam = relayout.get("scene.camera")
    if isinstance(cam, dict) and isinstance(cam.get("eye"), dict):
        return cam["eye"]
    if "eye" in relayout and isinstance(relayout["eye"], dict):
        return relayout["eye"]
    # Flattened Plotly keys
    x = relayout.get("scene.camera.eye.x")
    y = relayout.get("scene.camera.eye.y")
    z = relayout.get("scene.camera.eye.z")
    if x is not None and y is not None and z is not None:
        return {"x": x, "y": y, "z": z}
    return None


def _label_style(active: bool) -> dict:
    if active:
        return {"color": CUT_COLOR, "fontWeight": "600"}
    return {"color": "#333", "fontWeight": "400"}


def _slider(
    id_: str,
    label_id: str,
    label: str,
    min_v,
    max_v,
    value,
    step,
    marks=None,
):
    return html.Div(
        [
            html.Label(label, id=label_id, className="slider-label", style=_label_style(False)),
            dcc.Slider(
                id=id_,
                min=min_v,
                max=max_v,
                step=step,
                value=value,
                marks=marks or {},
                tooltip={"placement": "bottom", "always_visible": False},
                updatemode="mouseup",
            ),
        ],
        style={"marginBottom": "0.6rem"},
    )


def _cmd_figure(frame) -> go.Figure:
    if frame.empty:
        fig = go.Figure()
        fig.update_layout(title="CMD (empty selection)", template="plotly_white")
        return fig
    plot = subsample(frame, CMD_CAP, seed=1)
    fig = go.Figure(
        data=go.Histogram2d(
            x=plot["bp_rp"],
            y=plot["absolute_g_mag"],
            nbinsx=120,
            nbinsy=120,
            colorscale="Viridis",
            colorbar=dict(title="count"),
        )
    )
    fig.update_layout(
        title=f"CMD density — N={len(frame):,}",
        xaxis_title="BP − RP",
        yaxis_title="M_G (bright up)",
        yaxis_autorange="reversed",
        template="plotly_white",
        margin=dict(l=50, r=20, t=40, b=40),
        height=420,
    )
    return fig


def _xyz_figure(frame, scale: float, *, eye: dict | None = None) -> go.Figure:
    if frame.empty:
        fig = go.Figure()
        fig.update_layout(title="Galactic XYZ (empty)", template="plotly_white")
        return fig
    plot = subsample(frame, XYZ_CAP, seed=2)
    s = max(scale, 0.05)
    camera_eye = eye or dict(x=1.4, y=1.2, z=0.9)
    fig = go.Figure(
        data=go.Scatter3d(
            x=plot["x_pc"] / s,
            y=plot["y_pc"] / s,
            z=plot["z_pc"] / s,
            mode="markers",
            marker=dict(
                size=1.5,
                color=plot["absolute_g_mag"],
                colorscale="Plasma",
                opacity=0.55,
                colorbar=dict(title="M_G"),
            ),
            text=[f"G={g:.1f}" for g in plot["phot_g_mean_mag"]],
            hoverinfo="text",
        )
    )
    fig.update_layout(
        title=f"Galactic XYZ (pc / scale) — N={len(frame):,}",
        scene=dict(
            xaxis_title="X (GC)",
            yaxis_title="Y",
            zaxis_title="Z (NGP)",
            aspectmode="data",
            camera=dict(eye=camera_eye),
        ),
        template="plotly_white",
        margin=dict(l=0, r=0, t=40, b=0),
        height=420,
    )
    return fig


def _math_strip(n_sel: int, n_parent: int, state: SliderState, pin: dict | None) -> html.Div:
    pct = 100.0 * n_sel / n_parent if n_parent else 0.0
    pin_n = (pin or {}).get("n")
    if pin_n is not None:
        delta = n_sel - int(pin_n)
        sign = "+" if delta >= 0 else ""
        delta_s = f"ΔN vs pin = {sign}{delta:,}"
    else:
        base_n = n_parent  # retention vs full parent until pin
        delta = n_sel - base_n
        delta_s = f"ΔN vs parent = {delta:,}"

    return html.Div(
        [
            html.Div(
                [
                    html.Span("M_G identity  ", style={"color": IDENTITY_COLOR}),
                    html.Span(MG_PLAIN, style={"color": PHOTOMETRY_COLOR, "fontWeight": "600"}),
                ],
                style={"fontSize": "1.05rem"},
            ),
            html.Div(
                [
                    html.Span(
                        f"N = {n_sel:,} / {n_parent:,} ({pct:.1f}%)",
                        style={"color": GEOMETRY_COLOR, "fontWeight": "600"},
                    ),
                    html.Span("  ·  "),
                    html.Span(delta_s, style={"color": CUT_COLOR}),
                ],
                style={"marginTop": "0.3rem", "fontSize": "0.95rem"},
            ),
            html.Div(
                gloss(state),
                style={"marginTop": "0.25rem", "fontSize": "0.9rem", "color": CUT_COLOR},
            ),
        ]
    )


def _error_layout(message: str) -> html.Div:
    return html.Div(
        [
            html.H1("gaia-explore"),
            html.P(
                "Could not load the curated POC sample.",
                style={"color": "#a33a2c", "fontWeight": "600"},
            ),
            html.Pre(
                message,
                style={
                    "background": "#f8f0f0",
                    "padding": "1rem",
                    "whiteSpace": "pre-wrap",
                    "borderLeft": f"4px solid {PHOTOMETRY_COLOR}",
                },
            ),
            html.P(
                "Set GAIA_DS_CACHE_ROOT to the gaia-data-science cache root "
                "(see README).",
                style={"color": "#444"},
            ),
        ],
        style={"maxWidth": "720px", "margin": "2rem auto", "fontFamily": "system-ui, sans-serif"},
    )


def build_app() -> Dash:
    app = Dash(__name__)
    app.title = "gaia-explore"

    try:
        parent = load_parent()
    except FileNotFoundError as exc:
        app.layout = _error_layout(str(exc))
        return app

    n_parent = len(parent)
    path_s = str(poc_parquet_path())

    app.layout = html.Div(
        [
            html.H1("gaia-explore", style={"marginBottom": "0.15rem"}),
            html.P(
                "Explore the curated Gaia POC sample to find visually interesting "
                "selection controls. CMD + 3D update together; record beats into the "
                "video-agent pack under packs/ (script.md + controls.jsonl).",
                style={"color": "#444", "marginTop": 0},
            ),
            html.Div(
                id="math-strip",
                style={
                    "padding": "0.65rem 0.9rem",
                    "background": "linear-gradient(120deg,#f7f3ea,#e8eef5)",
                    "borderLeft": f"4px solid {CUT_COLOR}",
                    "marginBottom": "0.9rem",
                    "fontFamily": "Georgia, serif",
                },
            ),
            html.Div(
                [
                    html.Div(
                        [
                            html.H3("Selection", style={"marginTop": 0}),
                            html.Label("Multiscale preset"),
                            dcc.Dropdown(
                                id="preset",
                                options=preset_options(),
                                value="baseline",
                                clearable=False,
                                style={"marginBottom": "0.4rem"},
                            ),
                            html.Div(
                                [
                                    html.Button(
                                        "Apply preset",
                                        id="apply-preset",
                                        n_clicks=0,
                                        style={
                                            "padding": "0.35rem 0.65rem",
                                            "marginRight": "0.4rem",
                                            "cursor": "pointer",
                                        },
                                    ),
                                    html.Button(
                                        "Reset baseline",
                                        id="reset-baseline",
                                        n_clicks=0,
                                        style={"padding": "0.35rem 0.65rem", "cursor": "pointer"},
                                    ),
                                ],
                                style={"marginBottom": "0.75rem"},
                            ),
                            html.Button(
                                "Pin reference N",
                                id="pin-ref",
                                n_clicks=0,
                                style={
                                    "padding": "0.35rem 0.65rem",
                                    "marginBottom": "0.75rem",
                                    "cursor": "pointer",
                                    "border": f"1px solid {CUT_COLOR}",
                                    "background": "white",
                                    "color": CUT_COLOR,
                                },
                            ),
                            html.Div(
                                id="pin-status",
                                style={"fontSize": "0.85rem", "color": "#666", "marginBottom": "0.6rem"},
                            ),
                            _slider(
                                "poe",
                                "lbl-poe",
                                "ϖ/σ_ϖ min",
                                5,
                                50,
                                10,
                                1,
                                {5: "5", 10: "10", 30: "30", 50: "50"},
                            ),
                            _slider(
                                "ruwe",
                                "lbl-ruwe",
                                "RUWE max (5 = off)",
                                0.8,
                                5.0,
                                1.4,
                                0.05,
                                {1.0: "1", 1.4: "1.4", 5: "off"},
                            ),
                            _slider(
                                "plx",
                                "lbl-plx",
                                "ϖ min (mas)",
                                0,
                                20,
                                0,
                                0.5,
                                {0: "0", 5: "5", 10: "10", 20: "20"},
                            ),
                            _slider(
                                "gmax",
                                "lbl-gmax",
                                "G max",
                                12,
                                21,
                                21,
                                0.5,
                                {12: "12", 17: "17", 21: "21"},
                            ),
                            _slider(
                                "cerr",
                                "lbl-cerr",
                                "σ_BP−RP max",
                                0.01,
                                0.2,
                                0.05,
                                0.01,
                                {0.05: "0.05", 0.2: "0.2"},
                            ),
                            _slider(
                                "bmin",
                                "lbl-bmin",
                                "|b| min (deg)",
                                0,
                                60,
                                0,
                                1,
                                {0: "0", 20: "20", 40: "40", 60: "60"},
                            ),
                            _slider(
                                "bpmin",
                                "lbl-bpmin",
                                "BP−RP min",
                                -1,
                                2,
                                -0.5,
                                0.1,
                            ),
                            _slider(
                                "bpmax",
                                "lbl-bpmax",
                                "BP−RP max",
                                1,
                                5,
                                4.0,
                                0.1,
                            ),
                            _slider(
                                "scale",
                                "lbl-scale",
                                "3D scale (divide coords)",
                                0.25,
                                8,
                                1.0,
                                0.25,
                                {1: "1", 4: "4", 8: "8"},
                            ),
                            html.Label("Beat title"),
                            dcc.Input(
                                id="beat-title",
                                type="text",
                                value="",
                                placeholder="e.g. Tighten parallax S/N",
                                style={"width": "100%", "marginBottom": "0.4rem"},
                            ),
                            html.Label("Narration draft"),
                            dcc.Textarea(
                                id="beat-narration",
                                value="",
                                placeholder="One spoken sentence for this beat…",
                                style={"width": "100%", "height": "4.5rem"},
                            ),
                            html.Button(
                                "Record beat → pack",
                                id="record",
                                n_clicks=0,
                                style={
                                    "marginTop": "0.6rem",
                                    "padding": "0.45rem 0.8rem",
                                    "background": CUT_COLOR,
                                    "color": "white",
                                    "border": "none",
                                    "cursor": "pointer",
                                },
                            ),
                            html.Div(
                                id="record-status",
                                style={"marginTop": "0.4rem", "fontSize": "0.9rem"},
                            ),
                        ],
                        style={
                            "flex": "0 0 300px",
                            "paddingRight": "1rem",
                            "borderRight": "1px solid #ddd",
                        },
                    ),
                    html.Div(
                        [
                            dcc.Graph(id="cmd-fig"),
                            dcc.Graph(id="xyz-fig"),
                        ],
                        style={"flex": "1", "minWidth": "0", "paddingLeft": "1rem"},
                    ),
                ],
                style={"display": "flex", "alignItems": "flex-start"},
            ),
            html.P(
                f"Parent: {n_parent:,} · {path_s}",
                style={"fontSize": "0.8rem", "color": "#666", "marginTop": "0.8rem"},
            ),
            dcc.Store(id="parent-n", data=n_parent),
            dcc.Store(id="camera-eye", data=None),
            dcc.Store(id="pin-ref-store", data=None),
            dcc.Store(id="filtered-meta", data={"n": n_parent}),
        ],
        style={
            "maxWidth": "1200px",
            "margin": "0 auto",
            "padding": "1rem 1.2rem 2rem",
            "fontFamily": "system-ui, sans-serif",
        },
    )

    @callback(
        Output("poe", "value"),
        Output("ruwe", "value"),
        Output("plx", "value"),
        Output("gmax", "value"),
        Output("cerr", "value"),
        Output("bmin", "value"),
        Output("bpmin", "value"),
        Output("bpmax", "value"),
        Input("apply-preset", "n_clicks"),
        Input("reset-baseline", "n_clicks"),
        State("preset", "value"),
        prevent_initial_call=True,
    )
    def apply_or_reset(apply_clicks, reset_clicks, preset_key):
        triggered = ctx.triggered_id
        if triggered == "reset-baseline":
            state = BASELINE
        else:
            state = get_preset(preset_key or "baseline")
        return (
            state.parallax_over_error_min,
            state.ruwe_max,
            state.parallax_min_mas,
            state.g_mag_max,
            state.colour_error_max,
            state.abs_b_min_deg,
            state.bp_rp_min,
            state.bp_rp_max,
        )

    @callback(
        Output("camera-eye", "data"),
        Input("xyz-fig", "relayoutData"),
        State("camera-eye", "data"),
        prevent_initial_call=True,
    )
    def persist_camera(relayout, current):
        eye = _eye_from_relayout(relayout)
        return eye if eye is not None else (current if current is not None else no_update)

    @callback(
        Output("pin-ref-store", "data"),
        Output("pin-status", "children"),
        Input("pin-ref", "n_clicks"),
        State("filtered-meta", "data"),
        State("poe", "value"),
        State("ruwe", "value"),
        State("plx", "value"),
        State("gmax", "value"),
        State("cerr", "value"),
        State("bmin", "value"),
        State("bpmin", "value"),
        State("bpmax", "value"),
        prevent_initial_call=True,
    )
    def pin_reference(n_clicks, meta, poe, ruwe, plx, gmax, cerr, bmin, bpmin, bpmax):
        if not n_clicks:
            return no_update, no_update
        state = _slider_state(poe, ruwe, plx, gmax, cerr, bmin, bpmin, bpmax)
        n = int((meta or {}).get("n", 0))
        data = {"n": n, "state": state.as_dict()}
        return data, f"Pinned N = {n:,} · {gloss(state)}"

    @callback(
        Output("cmd-fig", "figure"),
        Output("math-strip", "children"),
        Output("filtered-meta", "data"),
        Output("lbl-poe", "style"),
        Output("lbl-ruwe", "style"),
        Output("lbl-plx", "style"),
        Output("lbl-gmax", "style"),
        Output("lbl-cerr", "style"),
        Output("lbl-bmin", "style"),
        Output("lbl-bpmin", "style"),
        Output("lbl-bpmax", "style"),
        Input("poe", "value"),
        Input("ruwe", "value"),
        Input("plx", "value"),
        Input("gmax", "value"),
        Input("cerr", "value"),
        Input("bmin", "value"),
        Input("bpmin", "value"),
        Input("bpmax", "value"),
        State("pin-ref-store", "data"),
        State("parent-n", "data"),
    )
    def update_filter_views(poe, ruwe, plx, gmax, cerr, bmin, bpmin, bpmax, pin, parent_n):
        state = _slider_state(poe, ruwe, plx, gmax, cerr, bmin, bpmin, bpmax)
        key = _state_key(state)
        if _FILTER_CACHE["state_key"] != key:
            filtered = apply_sliders(parent, state)
            _FILTER_CACHE["state_key"] = key
            _FILTER_CACHE["frame"] = filtered
            _FILTER_CACHE["n"] = len(filtered)
        else:
            filtered = _FILTER_CACHE["frame"]
        n_sel = _FILTER_CACHE["n"]
        n_par = int(parent_n or n_parent)
        cmd = _cmd_figure(filtered)
        strip = _math_strip(n_sel, n_par, state, pin)
        active = active_cut_fields(state)
        styles = (
            _label_style("parallax_over_error_min" in active),
            _label_style("ruwe_max" in active),
            _label_style("parallax_min_mas" in active),
            _label_style("g_mag_max" in active),
            _label_style("colour_error_max" in active),
            _label_style("abs_b_min_deg" in active),
            _label_style("bp_rp_min" in active),
            _label_style("bp_rp_max" in active),
        )
        return (cmd, strip, {"n": n_sel}, *styles)

    @callback(
        Output("xyz-fig", "figure"),
        Input("scale", "value"),
        Input("filtered-meta", "data"),
        State("camera-eye", "data"),
        State("poe", "value"),
        State("ruwe", "value"),
        State("plx", "value"),
        State("gmax", "value"),
        State("cerr", "value"),
        State("bmin", "value"),
        State("bpmin", "value"),
        State("bpmax", "value"),
    )
    def update_xyz(scale, _meta, eye, poe, ruwe, plx, gmax, cerr, bmin, bpmin, bpmax):
        state = _slider_state(poe, ruwe, plx, gmax, cerr, bmin, bpmin, bpmax)
        key = _state_key(state)
        if _FILTER_CACHE["state_key"] != key or _FILTER_CACHE["frame"] is None:
            filtered = apply_sliders(parent, state)
            _FILTER_CACHE["state_key"] = key
            _FILTER_CACHE["frame"] = filtered
            _FILTER_CACHE["n"] = len(filtered)
        else:
            filtered = _FILTER_CACHE["frame"]
        return _xyz_figure(filtered, float(scale), eye=eye if isinstance(eye, dict) else None)

    @callback(
        Output("record-status", "children"),
        Output("beat-title", "value"),
        Output("beat-narration", "value"),
        Input("record", "n_clicks"),
        State("poe", "value"),
        State("ruwe", "value"),
        State("plx", "value"),
        State("gmax", "value"),
        State("cerr", "value"),
        State("bmin", "value"),
        State("bpmin", "value"),
        State("bpmax", "value"),
        State("scale", "value"),
        State("beat-title", "value"),
        State("beat-narration", "value"),
        State("camera-eye", "data"),
        State("filtered-meta", "data"),
        prevent_initial_call=True,
    )
    def record(
        n_clicks,
        poe,
        ruwe,
        plx,
        gmax,
        cerr,
        bmin,
        bpmin,
        bpmax,
        scale,
        title,
        narration,
        eye,
        meta,
    ):
        if not n_clicks:
            return no_update, no_update, no_update
        state = _slider_state(poe, ruwe, plx, gmax, cerr, bmin, bpmin, bpmax)
        key = _state_key(state)
        if _FILTER_CACHE["state_key"] == key and _FILTER_CACHE["n"]:
            n_stars = int(_FILTER_CACHE["n"])
        else:
            filtered = apply_sliders(parent, state)
            n_stars = len(filtered)
        title = (title or "").strip() or gloss(state)[:60] or "Untitled beat"
        narration = (narration or "").strip() or (
            f"With these cuts the sample has {n_stars:,} stars; {gloss(state)}."
        )
        path, idx = append_beat(
            BeatSnapshot(
                title=title,
                narration=narration,
                n_stars=n_stars,
                state=state,
                scale=float(scale),
                camera_eye=eye if isinstance(eye, dict) else None,
            )
        )
        status = f"Scene {idx} → {path.name} + controls.jsonl (N={n_stars:,})"
        return status, "", ""

    return app


def main() -> None:
    app = build_app()
    app.run(debug=False, host="127.0.0.1", port=8050)


if __name__ == "__main__":
    main()
