"""MethodsBRoll — Q&A supplemental: how t-SNE / TriMap / PaCMAP handle the
closed cube vs the open box, with UMAP as the reference column.

2 rows (cube, box) x 4 columns (UMAP | t-SNE | TriMap | PaCMAP), revealed
column-by-column. The payload: four loss functions, four personalities —
UMAP marbles/unfolds, t-SNE shatters, TriMap refuses to unfold, PaCMAP
splits the difference. All embeddings precomputed (sprout-seeded) in
research/Modulation/datasets/snocone/.

Standalone Scene per the video-concat segment protocol: entry=blank,
exit=full grid held. ~30s.
  manim -ql scenes/methods_broll.py MethodsBRoll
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
N_SHOW = 2500
METHODS = ['umap', 'tsne', 'trimap', 'pacmap']
LABELS = {'umap': 'UMAP', 'tsne': 't-SNE', 'trimap': 'TriMap', 'pacmap': 'PaCMAP'}
VERDICTS = {'umap': 'marbles / unfolds', 'tsne': 'shatters',
            'trimap': 'smoothly projects the\noverlapping branch cuts',
            'pacmap': 'smoothly projects the\noverlapping branch cuts'}


def pcloud2d(E, cols, scale, origin):
    E = np.asarray(E, dtype=float)
    Ec = (E - E.mean(0)) * scale
    pm = PMobject(stroke_width=2.4)
    pm.add_points(np.column_stack([Ec[:, 0], Ec[:, 1], np.zeros(len(Ec))]) + origin,
                  color=WHITE)
    pm.rgbas = np.array([color_to_rgba(RUBIK[c]) for c in cols])
    return pm


class MethodsBRoll(Scene):
    def construct(self):
        self.camera.background_color = BLACK
        rng = np.random.default_rng(1163890791)

        clouds, labels = {}, {}
        panel_registry, panel_idx = {}, {}
        for obj, colfile in (('rubiks_cube', 'rubiks_cube_colors'),
                             ('openbox', 'openbox_colors')):
            C = json.load(open(DATA / f'{colfile}.json'))
            idx = rng.choice(len(C), size=min(N_SHOW, len(C)), replace=False)
            for m in METHODS:
                panel_idx[(obj, m)] = idx
                E = np.array(json.load(open(DATA / f'{obj}_{m}2d.json')))
                # scale each embedding to a common visual radius:
                Ec = E[idx] if len(E) > max(idx) else E
                span = np.abs(Ec - Ec.mean(0)).max()
                clouds[(obj, m)] = (Ec, [C[i] for i in idx], 1.15 / span)

        row_y = {'rubiks_cube': 1.45, 'openbox': -1.95}
        col_x = {m: x for m, x in zip(METHODS, (-4.9, -1.65, 1.65, 4.9))}

        rowlab = VGroup(
            Text('closed cube', font_size=20, color=GREY_B).rotate(PI/2).move_to([-6.55, row_y['rubiks_cube'], 0]),
            Text('open box', font_size=20, color=GREY_B).rotate(PI/2).move_to([-6.55, row_y['openbox'], 0]))
        self.play(FadeIn(rowlab, run_time=0.8))

        for m in METHODS:
            header = Text(LABELS[m], font_size=26, color=WHITE).move_to([col_x[m], 3.3, 0])
            verdict = Text(VERDICTS[m], font_size=12, color=GREY_B).next_to(header, DOWN, buff=0.12)
            panels = []
            for obj in ('rubiks_cube', 'openbox'):
                pm = pcloud2d(*clouds[(obj, m)][:2], clouds[(obj, m)][2],
                              np.array([col_x[m], row_y[obj], 0]))
                panel_registry[(obj, m)] = pm
                panels.append(pm)
            self.play(FadeIn(header, run_time=0.5))
            self.play(FadeIn(panels[0], run_time=1.0), FadeIn(panels[1], run_time=1.0))
            self.play(FadeIn(verdict, run_time=0.5))
            self.wait(1.2 if m != 'umap' else 2.0)

        self.wait(reading_time('four loss functions, four personalities — only the '
                               'locally-driven methods find the cross when topology permits'))

        # ── PHASE 2 (Heath): switch the view to the local entropy of the
        # principal-component index — the J_Delta-based ACA instrument
        # mavchin renders for FSK/FM — on the SAME eight embeddings.
        # Teal = coherent dominant axis among neighbors; rose = incoherent
        # (the marbling/branch-cut signature). Panels crossfade in place.
        # Canonical house ENTROPY_SPECTRUM (Mavchin, blue-orange colorblind-
        # safe; banded with snap discontinuities — matches cube_box_entropy.py
        # and the FSK/FM renders exactly):
        ENTROPY_SPECTRUM = [
            (0.000, '#00A1FF'), (0.139, '#00A1FF'),
            (0.140, '#999999'), (0.404, '#999999'),
            (0.470, '#CC8855'), (0.735, '#CC8855'),
            (1.000, '#FF5C00')]

        def entropy_rgba(h):
            import numpy as _np
            stops = ENTROPY_SPECTRUM
            for (v0, c0), (v1, c1) in zip(stops, stops[1:]):
                if h <= v1:
                    a0 = _np.array(color_to_rgba(c0))
                    a1 = _np.array(color_to_rgba(c1))
                    f = 0.0 if v1 == v0 else (h - v0) / (v1 - v0)
                    return a0 + (a1 - a0) * f
            return _np.array(color_to_rgba(stops[-1][1]))

        phase2_title = Text('local entropy of the principal-component index  '
                            '(blue = coherent, orange = incoherent)',
                            font_size=18, color=WHITE).move_to([0, -3.55, 0])
        anims = []
        for (obj, m), pm in panel_registry.items():
            H = np.array(json.load(open(DATA / f'{obj}_{m}_entropy.json')))
            Hs = H[panel_idx[(obj, m)]]
            new_pm = pm.copy()
            new_pm.rgbas = np.array([entropy_rgba(h) for h in Hs])
            anims.append(Transform(pm, new_pm))
        self.play(*anims, FadeIn(phase2_title), run_time=2.0)
        self.wait(reading_time('the instrument tells the same story: coherent blue '
                               'petals on the open box; orange incoherence wherever '
                               'the closed surface was folded together'))
