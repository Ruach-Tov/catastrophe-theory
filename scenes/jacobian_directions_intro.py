"""
Segment: Directional decomposition of J_Δ — softmax of partials.

First: define the function we're visualizing.
Then: show it applied to the FSK/FM projection.
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from ruach_manim import reading_time
from manim import *
import numpy as np


class JacobianDirections(Scene):
    """Softmax directional decomposition of J_Δ."""

    def construct(self):
        # === Define the function ===
        title = Text("Which features drive each UMAP direction?", font_size=28, color=WHITE)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title), run_time=1.5)
        self.wait(1)

        # The formula:
        formula = MathTex(
            r"\text{color}(p) = \mathrm{softmax}\!\left("
            r"\left|\frac{\Delta u_i}{\Delta x_k}\right|^2"
            r"\right)_{k=0,1,2}",
            font_size=34, color='#00A1FF',
        )
        formula.move_to(UP * 0.8)

        self.play(Write(formula), run_time=2)
        self.wait(1)

        # Explanation:
        explain = VGroup(
            Text("For each point in the UMAP embedding:", font_size=18, color=GREY_B),
            Text("  Which feature dimension k contributes most", font_size=18, color=WHITE),
            MathTex(r"\text{to each UMAP gradient direction } u_i \text{?}", font_size=26, color=WHITE),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        explain.move_to(DOWN * 0.5)

        self.play(FadeIn(explain), run_time=1.5)
        self.wait(1)

        # RGB legend:
        rgb_legend = VGroup(
            VGroup(Dot(ORIGIN, radius=0.08, color=RED), 
                   MathTex(r"x_0 \text{ dominant}", font_size=20, color=RED)
                   ).arrange(RIGHT, buff=0.15),
            VGroup(Dot(ORIGIN, radius=0.08, color=GREEN),
                   MathTex(r"x_1 \text{ dominant}", font_size=20, color=GREEN)
                   ).arrange(RIGHT, buff=0.15),
            VGroup(Dot(ORIGIN, radius=0.08, color=BLUE),
                   MathTex(r"x_2 \text{ dominant}", font_size=20, color='#5555FF')
                   ).arrange(RIGHT, buff=0.15),
            Text("white = all equal", font_size=16, color=GREY),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        rgb_legend.move_to(DOWN * 2.2)

        self.play(FadeIn(rgb_legend), run_time=1)
        self.wait(reading_time("softmax of partial derivatives which feature dominates "
                               "each UMAP direction red green blue white all equal"))

        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

        # === Apply to the mammoth (3D → RGB maps naturally) ===
        MAMMOTH = '/home/heath/Ruach-Tov/research/Modulation/datasets/mammoth'

        applied = Text("Applied to the Mammoth (3D → 2D, seed=8):", font_size=22, color=WHITE)
        self.play(Write(applied), run_time=1)
        self.wait(1)
        self.play(FadeOut(applied), run_time=0.5)

        # Show the directional decomposition plot (1x2: u0 and u1):
        dirs_img = ImageMobject(f'{MAMMOTH}/mammoth_directions_seed8_1x2.png')
        dirs_img.scale_to_fit_width(13)
        self.play(FadeIn(dirs_img), run_time=1.5)
        self.wait(10)  # hold for voice-over

        self.play(FadeOut(dirs_img), run_time=1.5)
