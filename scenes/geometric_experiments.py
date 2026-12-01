"""
Segment: Geometric experiments — thinness suite → cube/box analysis.

Thinness suite (15s) → Rubik's UMAP (Bocher, spliced separately)
→ cube/box directions (25s) → entropy heatmap → entropy histograms (25s)
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from manim import *
import numpy as np


class GeometricExperiments(Scene):
    """Thinness suite → cube/box directions → entropy."""

    def construct(self):
        SNOCONE = '/home/heath/Ruach-Tov/research/Modulation/datasets/snocone'

        # === Thinness Suite (15s) ===
        thin_img = ImageMobject(f'{SNOCONE}/thinness_suite_jacobian.png')
        thin_img.scale_to_fit_width(13)
        self.play(FadeIn(thin_img), run_time=1.5)
        self.wait(15)
        self.play(FadeOut(thin_img), run_time=1)

        # === (Rubik's UMAP splices in here as separate segment) ===
        # This segment ends, rubiks_umap.py plays, then we continue
        # with cube_box_post.py

        self.wait(0.5)


class CubeBoxPost(Scene):
    """After Rubik's UMAP: directions → entropy heatmap → histograms."""

    def construct(self):
        SNOCONE = '/home/heath/Ruach-Tov/research/Modulation/datasets/snocone'

        # === Cube vs Box Directions (25s) ===
        dirs_img = ImageMobject(f'{SNOCONE}/cube_vs_openbox_directions.png')
        dirs_img.scale_to_fit_width(13)
        self.play(FadeIn(dirs_img), run_time=1.5)
        self.wait(25)
        self.play(FadeOut(dirs_img), run_time=1)

        # === Entropy Heatmap — open box bottom row ===
        entropy_map = ImageMobject(f'{SNOCONE}/openbox_directional_entropy.png')
        entropy_map.scale_to_fit_width(13)
        self.play(FadeIn(entropy_map), run_time=1.5)
        self.wait(10)
        self.play(FadeOut(entropy_map), run_time=1)

        # === Entropy Histograms (25s) ===
        hist_img = ImageMobject(f'{SNOCONE}/cube_vs_openbox_entropy_histograms.png')
        hist_img.scale_to_fit_width(13)
        self.play(FadeIn(hist_img), run_time=1.5)
        self.wait(25)
        self.play(FadeOut(hist_img), run_time=1.5)
