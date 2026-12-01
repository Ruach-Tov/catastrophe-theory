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
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        
        pca_props = VGroup(
            Text("Analytical solution", font_size=16, color=GREY_B),
            Text("(eigendecomposition)", font_size=14, color=GREY),
            Text("Preserves global variance", font_size=16, color=GREY_B),
            Text("Deterministic", font_size=16, color=GREY_B),
            Text("Invertible", font_size=16, color=GREY_B),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        
        pca_all = VGroup(pca_desc, pca_props).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        pca_all.next_to(pca_header, DOWN, buff=0.4)
        pca_all.align_to(LEFT * 5.5, LEFT)
        
        self.play(FadeIn(pca_all), run_time=2)
        self.wait(2)
        
        # === UMAP description — the innocent version ===
        umap_desc = VGroup(
            Text("Nonlinear", font_size=22, color=WHITE),
            Text("Dimension Reducer", font_size=22, color=WHITE),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        
        umap_props = VGroup(
            Text("Stochastic (seed-dependent)", font_size=16, color=GREY_B),
            Text("Preserves local neighborhoods", font_size=16, color=GREY_B),
            Text("Not invertible", font_size=16, color=GREY_B),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        
        umap_all = VGroup(umap_desc, umap_props).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        umap_all.next_to(umap_header, DOWN, buff=0.4)
        umap_all.align_to(RIGHT * 1.5, LEFT)
        
        self.play(FadeIn(umap_all), run_time=2)
        self.wait(3)
        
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
        self.wait(2)
        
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
        
        self.play(FadeOut(summary), FadeOut(umap_header), run_time=1)
        
        # === Phase 8: Mammoth through the blue frustum ===
        # 3D mammoth on the left, frustum in the middle, UMAP embedding on the right
        
        MAMMOTH = '/home/heath/Ruach-Tov/research/Modulation/datasets/mammoth'
        
        # 3D mammoth point cloud:
        mammoth_3d = ImageMobject(f'{MAMMOTH}/mammoth_3d_4views.png')
        mammoth_3d.scale_to_fit_height(4)
        mammoth_3d.move_to(LEFT * 4)
        
        # Seed=8 canonical UMAP embedding:
        mammoth_umap = ImageMobject(f'{MAMMOTH}/mammoth_transversality.png')
        mammoth_umap.scale_to_fit_height(4)
        mammoth_umap.move_to(RIGHT * 4)
        mammoth_umap.set_opacity(0)
        
        # Show the 3D mammoth first:
        self.play(FadeIn(mammoth_3d), run_time=1.5)
        self.wait(1)
        
        # Build the frustum between them:
        src_s = np.array([-1.5, 0, 0])   # near the 3D mammoth
        dst_s = np.array([1.8, 0, 0])    # near the embedding
        u = np.array([1, 0, 0])           # horizontal axis
        n = np.array([0, 1, 0])           # vertical
        a0, a1 = 0.6, 1.6                # narrow at source, wide at embedding
        gap_s, gap_d = 0.3, 0.3
        p_src = src_s + u * gap_s
        p_dst = dst_s - u * gap_d
        
        frustum = VGroup(*[
            Polygon(
                p_src + n * a0 * k, p_src - n * a0 * k,
                p_dst - n * a1 * k, p_dst + n * a1 * k,
                fill_color='#00b7ff', fill_opacity=0.16,
                stroke_color='#40cfff', stroke_width=1.2, stroke_opacity=0.5,
            ) for k in (1.0, 0.72, 0.45)
        ])
        
        # Frustum appears (Heath's choreography):
        self.add(mammoth_umap)  # add but invisible
        frustum.save_state()
        frustum.set_opacity(0)
        self.play(Restore(frustum), run_time=0.8)
        self.wait(1.0)  # causal beat: projector exists FIRST
        
        # Embedding materializes:
        self.play(mammoth_umap.animate.set_opacity(1), run_time=2.0)
        self.play(FadeOut(frustum), run_time=0.6)
        
        self.wait(3)
        
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)
