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

from ruach_manim import reading_time
from manim import *
import numpy as np


class PCAvsUMAPReveal(Scene):
    """PCA vs UMAP — progressive reveal of what UMAP really is."""

    def construct(self):
        # === Two columns: PCA on left, UMAP on right ===
        
        pca_header = Text("PCA", font_size=48, color='#00A1FF', weight=BOLD)
        umap_header = Text("UMAP", font_size=48, color='#FF5C00', weight=BOLD)
        
        pca_header.move_to(LEFT * 3.5 + UP * 3)
        umap_header.move_to(RIGHT * 3.5 + UP * 3)
        
        divider = Line(UP * 3.5, DOWN * 3.5, color=GREY_D, stroke_width=1)
        
        self.play(Write(pca_header), Write(umap_header), Create(divider), run_time=1.5)
        self.wait(1)
        
        # === PCA description — straightforward ===
        pca_lines = [
            ("Linear", WHITE),
            ("Dimension Reducer", WHITE),
            ("", WHITE),
            ("Analytical solution", GREY_B),
            ("(eigendecomposition)", GREY_B),
            ("", WHITE),
            ("Preserves global variance", GREY_B),
            ("Deterministic", GREY_B),
            ("Invertible", GREY_B),
        ]
        
        pca_texts = VGroup()
        for text, color in pca_lines:
            if text:
                t = Text(text, font_size=20, color=color)
            else:
                t = Text(" ", font_size=10)  # spacer
            pca_texts.add(t)
        pca_texts.arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        pca_texts.next_to(pca_header, DOWN, buff=0.5)
        pca_texts.shift(LEFT * 1.5)
        
        self.play(FadeIn(pca_texts), run_time=2)
        self.wait(2)
        
        # === UMAP description — progressive reveal ===
        
        # First: the innocent version
        umap_line1 = Text("Nonlinear", font_size=20, color=WHITE)
        umap_line2 = Text("Dimension Reducer", font_size=20, color=WHITE)
        umap_line1.move_to(RIGHT * 3.5 + UP * 1.8)
        umap_line2.next_to(umap_line1, DOWN, buff=0.15, aligned_edge=LEFT)
        
        self.play(Write(umap_line1), Write(umap_line2), run_time=1)
        self.wait(2)
        
        # Add the gentle properties:
        umap_gentle = VGroup(
            Text("Stochastic (seed-dependent)", font_size=20, color=GREY_B),
            Text("Preserves local neighborhoods", font_size=20, color=GREY_B),
            Text("Not invertible", font_size=20, color=GREY_B),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        umap_gentle.next_to(umap_line2, DOWN, buff=0.4, aligned_edge=LEFT)
        
        self.play(FadeIn(umap_gentle), run_time=1.5)
        self.wait(3)
        
        # === The reveal — what UMAP really is ===
        self.play(
            FadeOut(pca_texts), FadeOut(pca_header),
            FadeOut(umap_line1), FadeOut(umap_line2), FadeOut(umap_gentle),
            FadeOut(divider),
            run_time=1,
        )
        
        # UMAP header stays, moves to center:
        self.play(umap_header.animate.move_to(UP * 3), run_time=0.8)
        
        # The progressive truth:
        truth_lines = [
            ("At its core:", GREY_B, 18),
            ("A spring model", WHITE, 28),
            ("with units in bits for distance", GREY_B, 20),
            ("", WHITE, 10),
            ("Optimized by:", GREY_B, 18),
            ("Stochastic gradient descent", WHITE, 24),
            ("(a form of simulated annealing)", GREY_B, 18),
            ("", WHITE, 10),
            ("With:", GREY_B, 18),
            ("Weak guarantees of local stability", WHITE, 22),
            ("that break down on closed surfaces", '#FF5C00', 20),
            ("", WHITE, 10),
            ("Producing:", GREY_B, 18),
            ("Marbling when data lie on", WHITE, 22),
            ("degenerate hyperplanes", '#FF5C00', 24),
            ("", WHITE, 10),
            ("i.e., projection catastrophes", '#EE3377', 20),
        ]
        
        truth_group = VGroup()
        for text, color, size in truth_lines:
            if text:
                t = Text(text, font_size=size, color=color)
            else:
                t = Text(" ", font_size=6)
            truth_group.add(t)
        truth_group.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        truth_group.next_to(umap_header, DOWN, buff=0.5)
        truth_group.shift(LEFT * 1)
        
        # Reveal line by line:
        for i, mob in enumerate(truth_group):
            if mob.text.strip():
                self.play(FadeIn(mob), run_time=0.4)
            else:
                self.add(mob)
        
        self.wait(reading_time(
            "A spring model with units in bits for distance "
            "optimized by stochastic gradient descent "
            "with weak guarantees of local stability "
            "that break down on closed surfaces "
            "producing marbling on degenerate hyperplanes "
            "projection catastrophes"))
        
        # === Final: the one-line summary ===
        self.play(*[FadeOut(mob) for mob in self.mobjects if mob != umap_header], run_time=1)
        
        summary = Text(
            "A spring-model data splatterer",
            font_size=32, color='#FF5C00',
        )
        summary.next_to(umap_header, DOWN, buff=0.8)
        
        self.play(Write(summary), run_time=1.5)
        self.wait(3)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)
