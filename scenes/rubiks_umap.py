"""RubiksUMAP — the topology-is-destiny animation (Heath, 2026-11-30; v2 12-01).

v2 (Heath's redesign after v1 hang): SOLID cube/box spin — 6 colored faces
as cheap Square mobjects — then DISSOLVE into the point cloud at rest.
Clouds are PMobject (single mobject holding all points): no per-Dot3D
overhead, which is what hung v1 (12k Dot3D mobjects).

2x2 progressive reveal:
  UL: solid Rubik cube fades in, tumbles, stops -> dissolves to point cloud
  UR: its UMAP(3D->2D) — the MARBLED disc
  LL: solid open box (no white face) same ritual
  LR: its UMAP — the clean CROSS unfolding

Standalone Scene per the video-concat segment protocol (Mavchin):
entry=blank/black, exit=2x2 held frame, ~25s.
  manim -pql scenes/rubiks_umap.py RubiksUMAP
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
# face -> (axis, sign) per rubiks_cube_meta.json scheme:
FACES = {'white': (2, +1), 'yellow': (2, -1), 'red': (0, +1),
         'orange': (0, -1), 'blue': (1, +1), 'green': (1, -1)}
N_SHOW = 3000


def _load(name, colors_name, rng):
    X = np.array(json.load(open(DATA / f'{name}_3d.json')))
    C = json.load(open(DATA / f'{colors_name}.json'))
    E = np.array(json.load(open(DATA / f'{name}_umap2d.json')))
    idx = rng.choice(len(X), size=min(N_SHOW, len(X)), replace=False)
    return X[idx], [C[i] for i in idx], E[idx]


def solid_cube(side, origin, skip=()):
    """Six colored faces as filled Squares — cheap to animate."""
    g = VGroup()
    for color, (ax, sg) in FACES.items():
        if color in skip:
            continue
        sq = Square(side_length=side, fill_color=RUBIK[color],
                    fill_opacity=1.0, stroke_width=0.5, stroke_color=GREY_D)
        sq.set_shade_in_3d(True)   # cairo depth-sort: without this the camera
                                   # draws faces in insertion order and the cube
                                   # shows its INTERIOR (Heath's screenshot bug)
        if ax == 0:
            sq.rotate(PI / 2, axis=UP)
        elif ax == 1:
            sq.rotate(PI / 2, axis=RIGHT)
        sq.shift(origin + np.eye(3)[ax] * sg * side / 2)
        g.add(sq)
    return g


def pcloud(points3d, cols, scale, origin, flat=False):
    """ONE PMobject carrying all points (v1 hang fix)."""
    P = (points3d - points3d.mean(0)) * scale
    if flat:
        P = np.column_stack([P[:, 0], P[:, 1], np.zeros(len(P))])
    pm = PMobject(stroke_width=3)
    pm.add_points(P + origin, color=WHITE)
    pm.rgbas = np.array([color_to_rgba(RUBIK[c]) for c in cols])
    return pm


def segment_rubiks_umap(scene):
    rng = np.random.default_rng(1163890791)
    Xc, Cc, Ec = _load('rubiks_cube', 'rubiks_cube_colors', rng)
    Xb, Cb, Eb = _load('openbox', 'openbox_colors', rng)

    # 3D anchors separated along world-Z (screen-vertical at phi=70);
    # 2D anchors in screen space (fixed-in-frame).
    UL, UR = np.array([-3.0, 0.0, 1.9]), np.array([3.4, 2.1, 0])
    LL, LR = np.array([-3.0, 0.0, -1.9]), np.array([3.4, -1.9, 0])
    SIDE, S3, S2 = 2.2, 0.022, 0.12
    AXIS = np.array([0.3, 0.2, 1.0])

    for (orig3, orig2, X, C, E, skip) in (
            (UL, UR, Xc, Cc, Ec, ()),
            (LL, LR, Xb, Cb, Eb, ('white',))):
        solid = solid_cube(SIDE, orig3, skip=skip)
        cloud = pcloud(X, C, S3, orig3)
        em = pcloud(E, C, S2, orig2, flat=True)
        # fade in solid, tumble, settle:
        scene.play(FadeIn(solid, run_time=1.2))
        scene.play(Rotate(solid, angle=2 * PI, axis=AXIS, about_point=orig3,
                          run_time=7.0, rate_func=rate_functions.ease_in_out_sine))
        # 7.0s per revolution (Heath: half the original rate — give the
        # audience time to register the shape)
        scene.wait(0.3)
        # dissolve solid -> point cloud (Heath's design):
        scene.play(FadeOut(solid, run_time=0.8), FadeIn(cloud, run_time=1.2))
        # projection beam -> embedding materializes.
        # Embeddings are FIXED-IN-FRAME (screen space): the 3D camera at
        # phi=70 would otherwise render the z=0 discs obliquely and the
        # quadrants would collide (v2 render showed exactly that).
        scene.add_fixed_in_frame_mobjects(em)
        em.set_opacity(0)
        # Electric-blue FRUSTUM of projection (Heath): a light-volume
        # trapezoid sitting strictly BETWEEN source and projection —
        # narrow aperture at the 3D object, wide at the embedding disc.
        # Drawn fixed-in-frame (screen space) since the embedding lives
        # there; screen positions of the 3D anchors approximated from
        # the phi=70/theta=-45 camera. Layered opacity = soft glow.
        src_s = np.array([-1.65, 1.05, 0]) if orig3[2] > 0 else np.array([-1.65, -1.55, 0])
        dst_s = np.array([*orig2[:2], 0])
        gap_s, gap_d = 1.25, 1.35        # clearance: no overlap with clouds
        u = (dst_s - src_s) / np.linalg.norm(dst_s - src_s)
        n = np.array([-u[1], u[0], 0])
        a0, a1 = 0.45, 1.15              # apertures: narrow at source, wide at disc
        p_src, p_dst = src_s + u * gap_s, dst_s - u * gap_d
        frustum = VGroup(*[
            Polygon(p_src + n * a0 * k, p_src - n * a0 * k,
                    p_dst - n * a1 * k, p_dst + n * a1 * k,
                    fill_color='#00b7ff', fill_opacity=0.16, stroke_color='#40cfff',
                    stroke_width=1.2, stroke_opacity=0.5)
            for k in (1.0, 0.72, 0.45)])
        scene.add_fixed_in_frame_mobjects(frustum)
        # fade in via stored target opacities — set_opacity(1) would stack
        # the three glow layers into solid blue (first render's mistake):
        frustum.save_state()
        frustum.set_opacity(0)
        scene.play(Restore(frustum), run_time=0.8)
        scene.wait(1.0)   # causal beat (Heath): the projector exists FIRST,
                          # visibly projecting — THEN its projection appears
        scene.play(em.animate.set_opacity(1), run_time=2.0)
        scene.play(FadeOut(frustum, run_time=0.6))
        scene.wait(0.4)

    scene.wait(reading_time('marbled chaos above; the clean unfolding below — '
                            'one face removed is the only difference'))


class RubiksUMAP(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=70 * DEGREES, theta=-45 * DEGREES)
        self.camera.background_color = BLACK
        segment_rubiks_umap(self)
