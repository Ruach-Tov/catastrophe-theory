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
        
        pca_header = Text("PCA", font_size=44, color='#00A1FF', weight=BOLD)
        umap_header = Text("UMAP", font_size=44, color='#FF5C00', weight=BOLD)
        
        pca_header.move_to(LEFT * 3.5 + UP * 3)
        umap_header.move_to(RIGHT * 3.5 + UP * 3)
        
        divider = Line(UP * 3.5, DOWN * 3.5, color=GREY_D, stroke_width=1)
        
        self.play(Write(pca_header), Write(umap_header), Create(divider), run_time=1.5)
        self.wait(1)
        
        # === PCA description ===
        pca_desc = VGroup(
            Text("Linear", font_size=22, color=WHITE),
            Text("Dimension Reducer", font_size=22, color=WHITE),
            Text(" ", font_size=8),
            Text("Analytical solution", font_size=18, color=GREY_B),
            Text("(eigendecomposition)", font_size=16, color=GREY),
            Text(" ", font_size=8),
            Text("Preserves global variance", font_size=18, color=GREY_B),
            Text("Deterministic", font_size=18, color=GREY_B),
            Text("Invertible", font_size=18, color=GREY_B),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        pca_desc.next_to(pca_header, DOWN, buff=0.4)
        pca_desc.align_to(pca_header, LEFT)
        
        self.play(FadeIn(pca_desc), run_time=2)
        self.wait(2)
        
        # === UMAP description — the innocent version ===
        umap_desc = VGroup(
            Text("Nonlinear", font_size=22, color=WHITE),
            Text("Dimension Reducer", font_size=22, color=WHITE),
            Text(" ", font_size=8),
            Text("Stochastic (seed-dependent)", font_size=18, color=GREY_B),
            Text("Preserves local neighborhoods", font_size=18, color=GREY_B),
            Text("Not invertible", font_size=18, color=GREY_B),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        umap_desc.next_to(umap_header, DOWN, buff=0.4)
        umap_desc.align_to(umap_header, LEFT)
        
        self.play(FadeIn(umap_desc), run_time=2)
        self.wait(3)
        
        # === The reveal — clear the stage ===
        self.play(
            FadeOut(pca_desc), FadeOut(pca_header),
            FadeOut(umap_desc), FadeOut(divider),
            run_time=1,
        )
        self.play(umap_header.animate.move_to(UP * 3), run_time=0.8)
        
        # Progressive truth, one block at a time:
        block1 = VGroup(
            Text("At its core:", font_size=18, color=GREY_B),
            Text("A spring model", font_size=28, color=WHITE),
            Text("with units in bits for distance", font_size=20, color=GREY_B),
        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        block1.move_to(UP * 1.2 + LEFT * 2)
        
        self.play(FadeIn(block1), run_time=1)
        self.wait(2)
        
        block2 = VGroup(
            Text("Optimized by:", font_size=18, color=GREY_B),
            Text("Stochastic gradient descent", font_size=24, color=WHITE),
            Text("(a form of simulated annealing)", font_size=18, color=GREY),
        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        block2.next_to(block1, DOWN, buff=0.4, aligned_edge=LEFT)
        
        self.play(FadeIn(block2), run_time=1)
        self.wait(2)
        
        block3 = VGroup(
            Text("With:", font_size=18, color=GREY_B),
            Text("Weak guarantees of local stability", font_size=22, color=WHITE),
            Text("that break down on closed surfaces", font_size=20, color='#FF5C00'),
        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        block3.next_to(block2, DOWN, buff=0.4, aligned_edge=LEFT)
        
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
            run_time=1,
        )
        
        summary = Text("A spring-model data splatterer", font_size=32, color='#FF5C00')
        summary.next_to(umap_header, DOWN, buff=1)
        
        self.play(Write(summary), run_time=1.5)
        self.wait(3)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)
