"""ConnectivityBRoll — Q&A supplemental: what does UMAP do with things that
ARE connected (helix tube, kissing chain) vs truly disjoint?

Act 1 (3D): the three kissing spheres (exact tangency, kiss-zone points
highlighted red/purple) tumble; the helix tube tumbles beside them.
Act 2 (projection): frustum beat, then the 2x5 grid of ALL TEN seeds of
kissing-sphere embeddings (identity preserved, chain SEVERED, kiss-scars
facing each other) + the helix torn into two strands.

Answer the grid teaches: UMAP never falsely merges; it freely falsely
splits — all its errors are fragmentation.

Segment contract: entry blank, exit grid held. ~35s.
  manim -ql scenes/connectivity_broll.py ConnectivityBRoll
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
SPHERE_COLS = {1: '#9ecae1', 2: '#fdd0a2', 3: '#a1d99b'}
N3, N2 = 2200, 1500


def pm_points(P, rgbas, stroke=2.2):
    pm = PMobject(stroke_width=stroke)
    pm.add_points(P, color=WHITE)
    pm.rgbas = np.asarray(rgbas)
    return pm


class ConnectivityBRoll(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=72 * DEGREES, theta=-40 * DEGREES)
        self.camera.background_color = BLACK
        rng = np.random.default_rng(1163890791)

        # ── data ──
        Xk = np.array(json.load(open(DATA / 'kissing_spheres_3d.json')))
        lab = np.array(json.load(open(DATA / 'kissing_spheres_labels.json')))
        from sklearn.neighbors import NearestNeighbors
        nn = NearestNeighbors(n_neighbors=21).fit(Xk)
        _, idx3 = nn.kneighbors(Xk)
        foreign = lab[idx3[:, 1:]] != lab[:, None]
        strong = foreign.sum(axis=1) >= 8
        kiss12, kiss23 = [], []
        for i in np.where(strong)[0]:
            fl = lab[idx3[i, 1:]][foreign[i]]
            partner = np.bincount(fl, minlength=4).argmax()
            (kiss12 if {lab[i], partner} == {1, 2} else kiss23).append(i)

        Xh = np.array(json.load(open(DATA / 'helix_tube_3d.json')))

        # ── Act 1: 3D objects ──
        sub = rng.choice(len(Xk), N3, replace=False)
        anchor_k = np.array([-3.1, 0, 1.6])
        Pk = (Xk[sub] - Xk.mean(0)) * 0.055 + anchor_k
        rgba_k = np.array([color_to_rgba(SPHERE_COLS[l]) for l in lab[sub]])
        # kiss points always included + bright:
        kiss_all = np.array(kiss12 + kiss23)
        Pk_kiss = (Xk[kiss_all] - Xk.mean(0)) * 0.055 + anchor_k
        rgba_kiss = np.array([color_to_rgba('#c41e3a')] * len(kiss12)
                             + [color_to_rgba('#7b2d8e')] * len(kiss23))
        cloud_k = pm_points(np.vstack([Pk, Pk_kiss]),
                            np.vstack([rgba_k, rgba_kiss]))

        subh = rng.choice(len(Xh), N3, replace=False)
        anchor_h = np.array([-3.1, 0, -1.8])
        Ph = (Xh[subh] - Xh.mean(0)) * 0.042 + anchor_h
        th = np.arctan2(Xh[subh][:, 1], Xh[subh][:, 0])
        rgba_h = np.array([color_to_rgba(interpolate_color(
            ManimColor('#ffd500'), ManimColor('#1b1bb3'),
            (t + np.pi) / (2 * np.pi)).to_hex()) for t in th])
        cloud_h = pm_points(Ph, rgba_h)

        lab1 = Text('three kissing spheres (tangent — connected)', font_size=16,
                    color=GREY_B).move_to([-3.2, 3.4, 0])
        lab2 = Text('helix tube (one connected curve)', font_size=16,
                    color=GREY_B).move_to([-3.2, -3.5, 0])
        self.add_fixed_in_frame_mobjects(lab1, lab2)
        lab1.set_opacity(0); lab2.set_opacity(0)

        self.play(FadeIn(cloud_k, run_time=1.2), lab1.animate.set_opacity(1))
        self.play(FadeIn(cloud_h, run_time=1.2), lab2.animate.set_opacity(1))
        self.play(Rotate(cloud_k, angle=2*PI, axis=np.array([0.25, 0.2, 1.0]),
                         about_point=anchor_k, run_time=7.0,
                         rate_func=rate_functions.ease_in_out_sine),
                  Rotate(cloud_h, angle=2*PI, axis=np.array([0.25, 0.2, 1.0]),
                         about_point=anchor_h, run_time=7.0,
                         rate_func=rate_functions.ease_in_out_sine))
        self.wait(0.4)

        # ── Act 2: frustum beat + projections ──
        frus_src = np.array([-1.5, 0.0, 0])
        frus_dst = np.array([0.6, 0.0, 0])
        u = np.array([1.0, 0, 0]); n = np.array([0, 1.0, 0])
        frustum = VGroup(*[
            Polygon(frus_src + n*0.5*k, frus_src - n*0.5*k,
                    frus_dst - n*2.9*k, frus_dst + n*2.9*k,
                    fill_color='#00b7ff', fill_opacity=0.16,
                    stroke_color='#40cfff', stroke_width=1.2, stroke_opacity=0.5)
            for k in (1.0, 0.72, 0.45)])
        self.add_fixed_in_frame_mobjects(frustum)
        frustum.save_state(); frustum.set_opacity(0)
        self.play(Restore(frustum), run_time=0.8)
        self.wait(1.0)   # causal beat

        # 2x5 grid of ten kissing embeddings (right side):
        grid_panels = Group()
        for gi, si in enumerate(range(10, 20)):
            E = np.array(json.load(open(DATA / f'kissing_spheres_umap2d_s{si}.json')))
            sub2 = rng.choice(len(E), N2, replace=False)
            sub2 = np.unique(np.concatenate([sub2, kiss_all]))
            cx = 1.42 + (gi % 5) * 1.32
            cy = 1.75 - (gi // 5) * 2.15
            Ec = (E[sub2] - E.mean(0)) * 0.048
            P = np.column_stack([Ec[:, 0], Ec[:, 1], np.zeros(len(Ec))]) + np.array([cx, cy, 0])
            rgba = np.array([color_to_rgba(
                '#c41e3a' if i in kiss12 else '#7b2d8e' if i in kiss23
                else SPHERE_COLS[lab[i]]) for i in sub2])
            grid_panels.add(pm_points(P, rgba, stroke=1.6))
        self.add_fixed_in_frame_mobjects(grid_panels)
        grid_panels.set_opacity(0)

        # helix embedding below the grid:
        Eh = np.array(json.load(open(DATA / 'helix_tube_umap2d.json')))
        Ehc = (Eh[subh] - Eh.mean(0)) * 0.085
        Phe = np.column_stack([Ehc[:, 0], Ehc[:, 1], np.zeros(len(Ehc))]) + np.array([4.2, -2.55, 0])
        cloud_he = pm_points(Phe, rgba_h, stroke=1.8)
        self.add_fixed_in_frame_mobjects(cloud_he)
        cloud_he.set_opacity(0)

        glab = Text('ten seeds: identity kept, chain severed — kiss-scars face each other',
                    font_size=14, color=GREY_B).move_to([4.2, 3.0, 0])
        hlab = Text('the connected tube: torn in two', font_size=14,
                    color=GREY_B).move_to([4.2, -1.25, 0])
        self.add_fixed_in_frame_mobjects(glab, hlab)
        glab.set_opacity(0); hlab.set_opacity(0)

        self.play(grid_panels.animate.set_opacity(1), glab.animate.set_opacity(1),
                  run_time=2.0)
        self.play(cloud_he.animate.set_opacity(1), hlab.animate.set_opacity(1),
                  run_time=1.5)
        self.play(FadeOut(frustum, run_time=0.6))
        self.wait(reading_time('UMAP never falsely merges, and freely falsely splits — '
                               'every error is fragmentation; the scars point back '
                               'to what was joined'))
