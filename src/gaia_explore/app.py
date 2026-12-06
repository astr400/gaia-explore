"""Plotly Dash: CMD + Galactic 3D + selection sliders + beat recorder."""

from __future__ import annotations

import plotly.graph_objects as go
from dash import Dash, Input, Output, State, callback, dcc, html, no_update

from gaia_explore.beats import BeatSnapshot, append_beat
from gaia_explore.coords import MG_TEX, subsample
from gaia_explore.data import load_parent, poc_parquet_path
from gaia_explore.filters import SliderState, apply_sliders, gloss

XYZ_CAP = 12_000
CMD_CAP = 80_000


def _slider(id_: str, label: str, min_v, max_v, value, step, marks=None):
    return html.Div(
        [
            html.Label(label, className="slider-label"),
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


def _xyz_figure(frame, scale: float) -> go.Figure:
    if frame.empty:
        fig = go.Figure()
        fig.update_layout(title="Galactic XYZ (empty)", template="plotly_white")
        return fig
    plot = subsample(frame, XYZ_CAP, seed=2)
    s = max(scale, 0.05)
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
            camera=dict(eye=dict(x=1.4, y=1.2, z=0.9)),
        ),
        template="plotly_white",
        margin=dict(l=0, r=0, t=40, b=0),
        height=420,
    )
    return fig


def build_app() -> Dash:
    parent = load_parent()
    app = Dash(__name__)
    app.title = "gaia-explore"

    app.layout = html.Div(
        [
            html.H1("gaia-explore", style={"marginBottom": "0.15rem"}),
            html.P(
                "Sliders reshape the sample; CMD + 3D + math update together. "
                "Record a beat for the video script.",
                style={"color": "#444", "marginTop": 0},
            ),
            html.Div(
                id="math-strip",
                style={
                    "padding": "0.65rem 0.9rem",
                    "background": "linear-gradient(120deg,#f7f3ea,#e8eef5)",
                    "borderLeft": "4px solid #2c5f8a",
                    "marginBottom": "0.9rem",
                    "fontFamily": "Georgia, serif",
                },
            ),
            html.Div(
                [
                    html.Div(
                        [
                            html.H3("Selection", style={"marginTop": 0}),
                            _slider(
                                "poe",
                                "ϖ/σ_ϖ min",
                                5,
                                50,
                                10,
                                1,
                                {5: "5", 10: "10", 30: "30", 50: "50"},
                            ),
                            _slider(
                                "ruwe",
                                "RUWE max (5 = off)",
                                0.8,
                                5.0,
                                1.4,
                                0.05,
                                {1.0: "1", 1.4: "1.4", 5: "off"},
                            ),
                            _slider(
                                "plx",
                                "ϖ min (mas)",
                                0,
                                20,
                                0,
                                0.5,
                                {0: "0", 5: "5", 10: "10", 20: "20"},
                            ),
                            _slider(
                                "gmax",
                                "G max",
                                12,
                                21,
                                21,
                                0.5,
                                {12: "12", 17: "17", 21: "21"},
                            ),
                            _slider(
                                "cerr",
                                "σ_BP−RP max",
                                0.01,
                                0.2,
                                0.05,
                                0.01,
                                {0.05: "0.05", 0.2: "0.2"},
                            ),
                            _slider(
                                "bmin",
                                "|b| min (deg)",
                                0,
                                60,
                                0,
                                1,
                                {0: "0", 20: "20", 40: "40", 60: "60"},
                            ),
                            _slider(
                                "bpmin",
                                "BP−RP min",
                                -1,
                                2,
                                -0.5,
                                0.1,
                            ),
                            _slider(
                                "bpmax",
                                "BP−RP max",
                                1,
                                5,
                                4.0,
                                0.1,
                            ),
                            _slider(
                                "scale",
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
                                "Record beat → script.md",
                                id="record",
                                n_clicks=0,
                                style={
                                    "marginTop": "0.6rem",
                                    "padding": "0.45rem 0.8rem",
                                    "background": "#2c5f8a",
                                    "color": "white",
                                    "border": "none",
                                    "cursor": "pointer",
                                },
                            ),
                            html.Div(id="record-status", style={"marginTop": "0.4rem", "fontSize": "0.9rem"}),
                        ],
                        style={
                            "flex": "0 0 280px",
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
                f"Parent: {len(parent):,} · {poc_parquet_path()}",
                style={"fontSize": "0.8rem", "color": "#666", "marginTop": "0.8rem"},
            ),
            dcc.Store(id="parent-n", data=len(parent)),
        ],
        style={
            "maxWidth": "1200px",
            "margin": "0 auto",
            "padding": "1rem 1.2rem 2rem",
            "fontFamily": "system-ui, sans-serif",
        },
    )

    @callback(
        Output("cmd-fig", "figure"),
        Output("xyz-fig", "figure"),
        Output("math-strip", "children"),
        Input("poe", "value"),
        Input("ruwe", "value"),
        Input("plx", "value"),
        Input("gmax", "value"),
        Input("cerr", "value"),
        Input("bmin", "value"),
        Input("bpmin", "value"),
        Input("bpmax", "value"),
        Input("scale", "value"),
    )
    def update_views(poe, ruwe, plx, gmax, cerr, bmin, bpmin, bpmax, scale):
        state = SliderState(
            parallax_over_error_min=float(poe),
            ruwe_max=float(ruwe),
            parallax_min_mas=float(plx),
            g_mag_max=float(gmax),
            colour_error_max=float(cerr),
            abs_b_min_deg=float(bmin),
            bp_rp_min=float(bpmin),
            bp_rp_max=float(bpmax),
        )
        filtered = apply_sliders(parent, state)
        cmd = _cmd_figure(filtered)
        xyz = _xyz_figure(filtered, float(scale))
        strip = [
            html.Strong(MG_TEX.replace("$", "")),
            html.Span(f"  ·  N = {len(filtered):,} / {len(parent):,}  ·  "),
            html.Span(gloss(state)),
        ]
        # Use MathJax-ish plain: Dash won't render $ by default; show unicode-ish
        strip = html.Div(
            [
                html.Div(MG_TEX.strip("$"), style={"fontSize": "1.15rem"}),
                html.Div(
                    f"N = {len(filtered):,} / {len(parent):,}  ·  {gloss(state)}",
                    style={"marginTop": "0.25rem", "fontSize": "0.95rem"},
                ),
            ]
        )
        return cmd, xyz, strip

    @callback(
        Output("record-status", "children"),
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
        State("xyz-fig", "relayoutData"),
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
        relayout,
    ):
        if not n_clicks:
            return no_update
        state = SliderState(
            parallax_over_error_min=float(poe),
            ruwe_max=float(ruwe),
            parallax_min_mas=float(plx),
            g_mag_max=float(gmax),
            colour_error_max=float(cerr),
            abs_b_min_deg=float(bmin),
            bp_rp_min=float(bpmin),
            bp_rp_max=float(bpmax),
        )
        filtered = apply_sliders(parent, state)
        title = (title or "").strip() or gloss(state)[:60] or "Untitled beat"
        narration = (narration or "").strip() or (
            f"With these cuts the sample has {len(filtered):,} stars; "
            f"{gloss(state)}."
        )
        eye = None
        if isinstance(relayout, dict):
            for key in ("scene.camera.eye", "scene.camera", "eye"):
                if key in relayout and isinstance(relayout[key], dict):
                    eye = relayout[key]
                    break
            # Plotly often nests under scene.camera.eye after drag
            cam = relayout.get("scene.camera")
            if isinstance(cam, dict) and "eye" in cam:
                eye = cam["eye"]
        path = append_beat(
            BeatSnapshot(
                title=title,
                narration=narration,
                n_stars=len(filtered),
                state=state,
                scale=float(scale),
                camera_eye=eye,
            )
        )
        return f"Appended to {path.name}"

    return app


def main() -> None:
    app = build_app()
    app.run(debug=False, host="127.0.0.1", port=8050)


if __name__ == "__main__":
    main()
