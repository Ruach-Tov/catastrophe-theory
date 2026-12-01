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
        thin_img.scale_to_fit_height(6.5)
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

        # === Entropy Heatmaps — cube then box (side by side layout) ===
        # Show both cube and box entropy heatmaps first:
        cube_entropy = ImageMobject(f'{SNOCONE}/rubiks_cube_directional_entropy.png')
        cube_entropy.scale_to_fit_width(13)
        self.play(FadeIn(cube_entropy), run_time=1.5)
        self.wait(12)  # half the time on heatmaps

        # Cross-fade to the open box entropy:
        box_entropy = ImageMobject(f'{SNOCONE}/openbox_directional_entropy.png')
        box_entropy.scale_to_fit_width(13)
        self.play(FadeOut(cube_entropy), FadeIn(box_entropy), run_time=1.5)
        self.wait(12)
        self.play(FadeOut(box_entropy), run_time=1)

        # === Entropy Histograms — same layout, linger 1s longer ===
        hist_img = ImageMobject(f'{SNOCONE}/cube_vs_openbox_entropy_histograms.png')
        hist_img.scale_to_fit_width(13)
        self.play(FadeIn(hist_img), run_time=1.5)
        self.wait(26)  # 25 + 1 extra to glance at means
        self.play(FadeOut(hist_img), run_time=1.5)
