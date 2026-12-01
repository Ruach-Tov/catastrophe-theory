"""RubiksUMAP — the topology-is-destiny animation (Heath, 2026-11-30).

2x2 progressive reveal:
  UL: Rubik's-colored cube cloud fades in, spins, stops at projection orientation
  UR: its UMAP(3D->2D) — the MARBLED disc (closed surface: no flat embedding)
  LL: open box (white face removed) fades in, spins, stops
  LR: its UMAP — the clean CROSS unfolding (disc topology: isometric flattening)

Composition: construct logic lives in segment functions taking (scene) —
spliceable under whatever segment/playlist protocol lands with Mavchin.
Data: research/Modulation/datasets/snocone/ (sprout-seeded, reproducible).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from ruach_manim import reading_time
from manim import *
import numpy as np
import json
from pathlib import Path

DATA = Path.home() / 'Ruach-Tov/research/Modulation/datasets/snocone'
RUBIK = {'white': '#f8f8f4', 'yellow': '#ffd500', 'red': '#c41e3a',
         'orange': '#ff5800', 'blue': '#0051ba', 'green': '#009e60'}
N_SHOW = 3000          # subsample for render weight (12k full is heavy; Merkle helps)


def _load(name, colors_name, rng):
    X = np.array(json.load(open(DATA / f'{name}_3d.json')))
    C = json.load(open(DATA / f'{colors_name}.json'))
    E = np.array(json.load(open(DATA / f'{name}_umap2d.json')))
    idx = rng.choice(len(X), size=min(N_SHOW, len(X)), replace=False)
    return X[idx], [C[i] for i in idx], E[idx]


def _cloud3d(X, cols, scale, origin):
    """Point cloud as Dot3D group, centered at origin (a 3D anchor point)."""
    Xc = (X - X.mean(0)) * scale
    return VGroup(*[
        Dot3D(point=origin + Xc[i], radius=0.018, color=cols[i])
        for i in range(len(Xc))])


def _cloud2d(E, cols, scale, origin):
    Ec = (E - E.mean(0)) * scale
    return VGroup(*[
        Dot(point=origin + np.array([*Ec[i], 0]), radius=0.016, color=cols[i])
        for i in range(len(Ec))])


def segment_rubiks_umap(scene):
    """The full 2x2 reveal. ENTRY: blank frame, 3D camera phi=70, theta=-45.
    EXIT: four panels on screen (persist for the closing beat)."""
    rng = np.random.default_rng(1163890791)        # sprout[0] — display subsample
    Xc, Cc, Ec = _load('rubiks_cube', 'rubiks_cube_colors', rng)
    Xb, Cb, Eb = _load('openbox', 'openbox_colors', rng)

    UL, UR = np.array([-3.2, 2.0, 0]), np.array([3.2, 2.0, 0])
    LL, LR = np.array([-3.2, -2.0, 0]), np.array([3.2, -2.0, 0])
    S3, S2 = 0.022, 0.11

    cube = _cloud3d(Xc, Cc, S3, UL)
    box  = _cloud3d(Xb, Cb, S3, LL)
    em_cube = _cloud2d(Ec, Cc, S2, UR)
    em_box  = _cloud2d(Eb, Cb, S2, LR)

    # ── UL: cube fades in, spins, stops at canonical orientation ──
    scene.play(FadeIn(cube, run_time=1.5))
    scene.play(Rotate(cube, angle=2*PI, axis=np.array([0.3, 0.2, 1.0]),
                      about_point=UL, run_time=4, rate_func=rate_functions.ease_in_out_sine))
    scene.wait(0.4)

    # ── UR: "projection" sweep — a translucent plane sweeps the cube, embedding forms ──
    beam = Line(UL, UR, stroke_width=2, color=GREY_B)
    scene.play(Create(beam, run_time=0.6))
    scene.play(FadeIn(em_cube, lag_ratio=0.002, run_time=2.5))
    scene.play(FadeOut(beam, run_time=0.4))
    scene.wait(0.6)

    # ── LL: open box fades in, spins, stops ──
    scene.play(FadeIn(box, run_time=1.5))
    scene.play(Rotate(box, angle=2*PI, axis=np.array([0.3, 0.2, 1.0]),
                      about_point=LL, run_time=4, rate_func=rate_functions.ease_in_out_sine))
    scene.wait(0.4)

    # ── LR: its projection — the cross unfolds ──
    beam2 = Line(LL, LR, stroke_width=2, color=GREY_B)
    scene.play(Create(beam2, run_time=0.6))
    scene.play(FadeIn(em_box, lag_ratio=0.002, run_time=2.5))
    scene.play(FadeOut(beam2, run_time=0.4))

    # closing beat: the contrast sits on screen
    scene.wait(reading_time('marbled chaos above; the clean unfolding below — '
                            'one face removed is the only difference'))


class RubiksUMAP(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-45 * DEGREES)
        self.camera.background_color = BLACK
        segment_rubiks_umap(self)
