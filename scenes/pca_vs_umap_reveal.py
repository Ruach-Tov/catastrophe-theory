"""
Segment: PCA vs UMAP — from "dimension reducer" to "spring-model splatterer."

The reveal:
  PCA: "Linear Dimension Reducer" (safe, analytical, understood)
  UMAP: "Dimension Reducer" → "...but not linear" → the full truth
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from ruach_manim import text_stack, reading_time
from manim import *
import numpy as np


class PCAvsUMAPReveal(Scene):
    """PCA vs UMAP — progressive reveal of what UMAP really is."""

    def construct(self):
        # === Two columns: PCA on left, UMAP on right ===
        
        pca_header = Text("PCA", font_size=44, color='#00A1FF', weight=BOLD)
        umap_header = Text("UMAP", font_size=44, color='#FF5C00', weight=BOLD)
        
        pca_header.move_to(LEFT * 3.5 + UP * 3)
        umap_header.move_to(RIGHT * 3.5 + UP * 3)
        
        divider = Line(UP * 3.5, DOWN * 3.5, color=GREY_D, stroke_width=1)
        
        self.play(Write(pca_header), Write(umap_header), Create(divider), run_time=1.5)
        self.wait(1)
        
        # === Two-column comparison — paired text_stacks (Heath/Mavchin:
        # corresponding qualities FACE each other; blank breathing room
        # between items). Alignment trick: text_stack's pitch derives from
        # a reference glyph at each line's font_size — so two stacks with
        # IDENTICAL per-row font-size sequences and the same y_top align
        # row-for-row exactly. ' ' = placeholder (keeps the row), None =
        # inter-item gap (same gap both sides since prior pitches match).
        PCA_X, UMAP_X = -5.5, 1.5
        TOP_Y = 1.9
        pca_all = text_stack([
            ("Linear", {'font_size': 22, 'color': WHITE}),
            ("Dimension Reducer", {'font_size': 22, 'color': WHITE}),
            None,
            ("Analytical", {'font_size': 16, 'color': GREY_B}),
            ("(eigendecomposition)", {'font_size': 14, 'color': GREY}),
            None,
            ("Deterministic", {'font_size': 16, 'color': GREY_B}),
            None,
            ("Preserves global variance", {'font_size': 16, 'color': GREY_B}),
            None,
            ("Invertible", {'font_size': 16, 'color': GREY_B}),
        ], x_left=PCA_X, y_top=TOP_Y)
        umap_all = text_stack([
            ("Nonlinear", {'font_size': 22, 'color': WHITE}),
            ("Dimension Reducer", {'font_size': 22, 'color': WHITE}),
            None,
            ("Algorithmic perturbation", {'font_size': 16, 'color': GREY_B}),
            ("(gradient descent)", {'font_size': 14, 'color': GREY}),
            None,
            ("Stochastic (seed-dependent)", {'font_size': 16, 'color': GREY_B}),
            None,
            ("Preserves local neighborhoods", {'font_size': 16, 'color': GREY_B}),
            None,
            ("Not invertible", {'font_size': 16, 'color': GREY_B}),
        ], x_left=UMAP_X, y_top=TOP_Y)

        self.play(FadeIn(pca_all), run_time=2)
        self.wait(2)
        self.play(FadeIn(umap_all), run_time=2)
        self.wait(8)
        
        # === The reveal — clear the stage ===
        self.play(
            FadeOut(pca_all), FadeOut(pca_header),
            FadeOut(umap_all), FadeOut(divider),
            run_time=1,
        )
        self.play(umap_header.animate.move_to(UP * 3), run_time=0.8)
        
        # Progressive truth, blocks appear then brace connects them:
        block1 = VGroup(
            Text("At its core:", font_size=16, color=GREY_B),
            Text("A spring model", font_size=26, color=WHITE),
            Text("with units in bits for distance", font_size=18, color=GREY_B),
        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        block1.move_to(UP * 1.5 + LEFT * 2)
        
        self.play(FadeIn(block1), run_time=1)
        self.wait(1)

        # Brief spring illustration: two balls connected by a spring, wobble:
        ball_l = Dot(LEFT * 1.5 + DOWN * 2, radius=0.15, color='#00A1FF')
        ball_r = Dot(RIGHT * 1.5 + DOWN * 2, radius=0.15, color='#FF5C00')
        spring_line = DashedLine(
            ball_l.get_center(), ball_r.get_center(),
            dash_length=0.08, color=GREY_B, stroke_width=2,
        )
        spring_group = VGroup(ball_l, spring_line, ball_r)

        self.play(FadeIn(spring_group), run_time=0.5)

        # Wobble: balls oscillate toward and away from each other:
        self.play(
            ball_l.animate.shift(RIGHT * 0.4),
            ball_r.animate.shift(LEFT * 0.4),
            run_time=0.3, rate_func=there_and_back,
        )
        self.play(
            ball_l.animate.shift(RIGHT * 0.2),
            ball_r.animate.shift(LEFT * 0.2),
            run_time=0.25, rate_func=there_and_back,
        )
        self.play(
            ball_l.animate.shift(RIGHT * 0.1),
            ball_r.animate.shift(LEFT * 0.1),
            run_time=0.2, rate_func=there_and_back,
        )

        self.play(FadeOut(spring_group), run_time=0.5)
        self.wait(0.5)
        
        block2 = VGroup(
            Text("Optimized by:", font_size=16, color=GREY_B),
            Text("Stochastic gradient descent", font_size=22, color=WHITE),
        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        block2.next_to(block1, DOWN, buff=0.35, aligned_edge=LEFT)
        
        self.play(FadeIn(block2), run_time=1)
        self.wait(1)
        
        # Curly brace connecting block1 + block2 → "simulated annealing":
        brace_top = block1.get_right() + RIGHT * 0.2
        brace_bot = block2.get_right() + RIGHT * 0.2
        # Use the midpoints on the right side:
        brace = BraceBetweenPoints(
            np.array([block1.get_right()[0] + 0.15, block1.get_top()[1], 0]),
            np.array([block2.get_right()[0] + 0.15, block2.get_bottom()[1], 0]),
            direction=RIGHT, color=GREY_B, buff=0.1,
        )
        brace.set_stroke(width=1.5)
        
        sa_text = Text("a form of\nsimulated annealing", font_size=16, color='#FF5C00')
        sa_text.next_to(brace, RIGHT, buff=0.2)
        
        self.play(Create(brace), Write(sa_text), run_time=1.5)
        self.wait(2)
        
        block3 = VGroup(
            Text("With:", font_size=16, color=GREY_B),
            Text("Weak guarantees of local stability", font_size=20, color=WHITE),
            Text("that break down on closed surfaces", font_size=18, color='#FF5C00'),
        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        block3.next_to(block2, DOWN, buff=0.35, aligned_edge=LEFT)
        
        self.play(FadeIn(block3), run_time=1)
        self.wait(2)
        
        block4 = VGroup(
            Text("Producing:", font_size=18, color=GREY_B),
            Text("Marbling when data lie on", font_size=22, color=WHITE),
            Text("degenerate hyperplanes", font_size=24, color='#FF5C00'),
        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        block4.next_to(block3, DOWN, buff=0.4, aligned_edge=LEFT)
        
        self.play(FadeIn(block4), run_time=1)
        self.wait(1)
        
        # The punchline:
        punchline = Text("i.e., projection catastrophes", font_size=20, color='#EE3377')
        punchline.next_to(block4, DOWN, buff=0.3, aligned_edge=LEFT)
        self.play(Write(punchline), run_time=1)
        
        self.wait(reading_time(
            "A spring model with units in bits "
            "stochastic gradient descent simulated annealing "
            "weak guarantees of local stability "
            "marbling on degenerate hyperplanes "
            "projection catastrophes"))
        
        # === Final: the one-line summary ===
        self.play(
            FadeOut(block1), FadeOut(block2), FadeOut(block3),
            FadeOut(block4), FadeOut(punchline),
            FadeOut(brace), FadeOut(sa_text),
            run_time=1,
        )
        
        summary = Text("A spring-model data splatterer", font_size=32, color='#FF5C00')
        summary.next_to(umap_header, DOWN, buff=1)
        
        self.play(Write(summary), run_time=1.5)
        self.wait(2)
        
        # Fade everything — Phase 8 (mammoth) is a separate segment
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)
