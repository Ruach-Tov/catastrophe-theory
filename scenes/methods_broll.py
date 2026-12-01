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
            'trimap': 'refuses to unfold', 'pacmap': 'splits the difference'}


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
        for obj, colfile in (('rubiks_cube', 'rubiks_cube_colors'),
                             ('openbox', 'openbox_colors')):
            C = json.load(open(DATA / f'{colfile}.json'))
            idx = rng.choice(len(C), size=min(N_SHOW, len(C)), replace=False)
            for m in METHODS:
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
            verdict = Text(VERDICTS[m], font_size=15, color=GREY_B).next_to(header, DOWN, buff=0.12)
            panels = [pcloud2d(*clouds[(obj, m)][:2], clouds[(obj, m)][2],
                               np.array([col_x[m], row_y[obj], 0]))
                      for obj in ('rubiks_cube', 'openbox')]
            self.play(FadeIn(header, run_time=0.5))
            self.play(FadeIn(panels[0], run_time=1.0), FadeIn(panels[1], run_time=1.0))
            self.play(FadeIn(verdict, run_time=0.5))
            self.wait(1.2 if m != 'umap' else 2.0)

        self.wait(reading_time('four loss functions, four personalities — only the '
                               'locally-driven methods find the cross when topology permits'))
