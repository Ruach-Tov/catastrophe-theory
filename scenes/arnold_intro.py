"""
Segment: Arnol'd's Catastrophe Theory — book cover + Fig 1 + Fig 2.

Shows the book cover with citation, then transitions to
Arnold Figure 1 (sphere projection) and Figure 2 (the fold).
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from ruach_manim import reading_time
from manim import *
import numpy as np


class ArnoldIntro(Scene):
    """Book cover → Fig 1 → Fig 2."""

    def construct(self):
        BOOK = '/home/heath/Ruach-Tov/Downloads/Image - Book - Catastrophe Theory - Arnold.jpg'

        # === Book cover on the left, citation on the right ===
        cover = ImageMobject(BOOK)
        cover.scale_to_fit_height(5)
        cover.move_to(LEFT * 3)

        citation = VGroup(
            Text("Vladimir I. Arnol'd", font_size=24, color=WHITE),
            Text(" ", font_size=6),
            Text("Catastrophe Theory", font_size=28, color='#00A1FF', weight=BOLD),
            Text("Third Edition", font_size=18, color=GREY_B),
            Text(" ", font_size=6),
            Text("Springer-Verlag, 1992", font_size=16, color=GREY),
            Text(" ", font_size=10),
            Text("Originally: Теория катастроф", font_size=14, color=GREY_D),
            Text("Moscow, 1983", font_size=14, color=GREY_D),
        ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        citation.move_to(RIGHT * 2.5)

        self.play(FadeIn(cover), run_time=1.5)
        self.play(FadeIn(citation), run_time=1.5)
        self.wait(reading_time("Vladimir Arnol'd Catastrophe Theory Third Edition Springer"))

        self.play(FadeOut(cover), FadeOut(citation), run_time=1)

        # === Arnold Fig. 1 — sphere → plane projection ===
        fig1_label = Text("Arnol'd, Figure 1", font_size=24, color=WHITE)
        fig1_label.to_edge(UP, buff=0.3)

        fig1_desc = Text("Projection of the sphere onto the plane",
                         font_size=18, color=GREY_B)
        fig1_desc.next_to(fig1_label, DOWN, buff=0.2)

        self.play(Write(fig1_label), Write(fig1_desc), run_time=1)

        # Simple illustration: a circle (sphere profile) with arrows down to a line (plane):
        sphere = Circle(radius=1.5, color='#00A1FF', stroke_width=2)
        sphere.move_to(UP * 0.5)

        plane = Line(LEFT * 3, RIGHT * 3, color=GREY, stroke_width=1.5)
        plane.move_to(DOWN * 2)

        # Projection rays:
        rays = VGroup()
        for x in np.linspace(-1.4, 1.4, 9):
            y_sphere = np.sqrt(max(0, 1.5**2 - x**2))
            start_top = np.array([x, 0.5 + y_sphere, 0])
            start_bot = np.array([x, 0.5 - y_sphere, 0])
            end = np.array([x, -2, 0])
            rays.add(DashedLine(start_top, end, color=YELLOW_A, stroke_width=0.5,
                                dash_length=0.05, stroke_opacity=0.3))
            rays.add(DashedLine(start_bot, end, color=YELLOW_A, stroke_width=0.5,
                                dash_length=0.05, stroke_opacity=0.3))

        # The fold at the limb:
        limb_left = Dot(np.array([-1.5, 0.5, 0]), color=RED, radius=0.06)
        limb_right = Dot(np.array([1.5, 0.5, 0]), color=RED, radius=0.06)
        fold_label = Text("fold", font_size=14, color=RED)
        fold_label.next_to(limb_right, RIGHT, buff=0.15)

        self.play(Create(sphere), Create(plane), run_time=1)
        self.play(Create(rays), run_time=1)
        self.play(FadeIn(limb_left), FadeIn(limb_right), Write(fold_label), run_time=0.8)
        self.wait(3)

        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

        # === Arnold Fig. 2 — the fold (Whitney) ===
        fig2_label = Text("Arnol'd, Figure 2", font_size=24, color=WHITE)
        fig2_label.to_edge(UP, buff=0.3)

        fig2_desc = Text("The fold — Whitney's first singularity",
                         font_size=18, color=GREY_B)
        fig2_desc.next_to(fig2_label, DOWN, buff=0.2)

        self.play(Write(fig2_label), Write(fig2_desc), run_time=1)

        # The fold: a curved surface that folds over itself:
        # Draw as a parametric curve that doubles back:
        fold_curve = ParametricFunction(
            lambda t: np.array([t, t**2 - 1, 0]),
            t_range=[-1.8, 1.8],
            color='#00A1FF', stroke_width=3,
        )
        fold_curve.shift(DOWN * 0.5)

        # The fold point at the bottom:
        fold_point = Dot(np.array([0, -1.5, 0]), color=RED, radius=0.08)
        fold_text = Text("fold point", font_size=14, color=RED)
        fold_text.next_to(fold_point, DOWN, buff=0.15)

        # Two pre-images mapping to the same projection:
        pre_a = Dot(np.array([-1.2, -0.06, 0]), color='#FF5C00', radius=0.06)
        pre_b = Dot(np.array([1.2, -0.06, 0]), color='#FF5C00', radius=0.06)
        proj_pt = Dot(np.array([0, -2.5, 0]), color='#FF5C00', radius=0.06)

        arrow_a = DashedLine(pre_a.get_center(), proj_pt.get_center(),
                              color='#FF5C00', stroke_width=1, dash_length=0.05)
        arrow_b = DashedLine(pre_b.get_center(), proj_pt.get_center(),
                              color='#FF5C00', stroke_width=1, dash_length=0.05)

        two_to_one = Text("two pre-images → one projection", font_size=14, color='#FF5C00')
        two_to_one.next_to(proj_pt, DOWN, buff=0.2)

        self.play(Create(fold_curve), run_time=1.5)
        self.play(FadeIn(fold_point), Write(fold_text), run_time=0.8)
        self.play(FadeIn(pre_a), FadeIn(pre_b), FadeIn(proj_pt),
                  Create(arrow_a), Create(arrow_b), run_time=1)
        self.play(Write(two_to_one), run_time=0.8)
        self.wait(3)

        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)
