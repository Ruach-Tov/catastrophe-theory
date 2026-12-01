"""
Segment: "What is UMAP?" — unpacking the acronym.

UMAP → Uniform Manifold Approximation and Projection
Each word gets its own moment with a definition.
Then transition to the paper citation.
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from ruach_manim import reading_time
from manim import *
import numpy as np


class WhatIsUMAP(Scene):
    """Unpack the UMAP acronym with definitions."""

    def construct(self):
        # === Phase 1: "What is UMAP?" ===
        question = Text("What is UMAP?", font_size=42, color=WHITE)
        self.play(Write(question), run_time=1.5)
        self.wait(2)

        # Fade to just "UMAP":
        umap_text = Text("UMAP", font_size=48, color=WHITE)
        self.play(Transform(question, umap_text), run_time=1)
        self.wait(1)

        # === Phase 2: Arrange vertically, expand acronym ===
        self.play(FadeOut(question), run_time=0.5)

        # Build the vertical acronym with expansions:
        U = Text("U", font_size=44, color='#00A1FF', weight=BOLD)
        M = Text("M", font_size=44, color='#00A1FF', weight=BOLD)
        A = Text("A", font_size=44, color='#00A1FF', weight=BOLD)
        P = Text("P", font_size=44, color='#00A1FF', weight=BOLD)

        u_full = Text("niform", font_size=36, color=WHITE)
        m_full = Text("anifold", font_size=36, color=WHITE)
        a_full = Text("pproximation and", font_size=36, color=WHITE)
        p_full = Text("rojection", font_size=36, color=WHITE)

        # Position vertically on the left:
        letters = VGroup(U, M, A, P).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        letters.shift(LEFT * 4)

        # Expansions to the right of each letter:
        u_full.next_to(U, RIGHT, buff=0.08)
        m_full.next_to(M, RIGHT, buff=0.08)
        a_full.next_to(A, RIGHT, buff=0.08)
        p_full.next_to(P, RIGHT, buff=0.08)

        # Animate: letters appear, then expansions:
        self.play(Write(U), run_time=0.3)
        self.play(Write(M), run_time=0.3)
        self.play(Write(A), run_time=0.3)
        self.play(Write(P), run_time=0.3)
        self.wait(0.5)

        self.play(Write(u_full), run_time=0.5)
        self.play(Write(m_full), run_time=0.5)
        self.play(Write(a_full), run_time=0.5)
        self.play(Write(p_full), run_time=0.5)
        self.wait(2)

        # === Phase 3: Fade all except "Uniform", show definition ===
        self.play(
            FadeOut(M), FadeOut(m_full),
            FadeOut(A), FadeOut(a_full),
            FadeOut(P), FadeOut(p_full),
            run_time=1,
        )

        # Move "Uniform" to center-top:
        uniform_word = VGroup(U, u_full)
        self.play(uniform_word.animate.move_to(UP * 2.5), run_time=0.8)

        uniform_def = Text(
            '"UMAP constructs a fuzzy topological representation\n'
            'by assuming the data is uniformly distributed\n'
            'on a Riemannian manifold."',
            font_size=20, color=GREY_B,
        )
        uniform_def.next_to(uniform_word, DOWN, buff=0.5)
        self.play(FadeIn(uniform_def), run_time=1)
        self.wait(reading_time(
            "UMAP constructs a fuzzy topological representation "
            "by assuming the data is uniformly distributed "
            "on a Riemannian manifold"))
        
        self.play(FadeOut(uniform_def), FadeOut(uniform_word), run_time=1)

        # === Phase 4: "Manifold" with definition ===
        M2 = Text("M", font_size=44, color='#00A1FF', weight=BOLD)
        m2_full = Text("anifold", font_size=36, color=WHITE)
        manifold_word = VGroup(M2, m2_full).arrange(RIGHT, buff=0.08)
        manifold_word.move_to(UP * 2.5)

        self.play(Write(manifold_word), run_time=0.8)

        manifold_def = Text(
            "A topological space that locally resembles\n"
            "Euclidean space. Near each point, the data\n"
            "looks flat — but globally it may curve.",
            font_size=20, color=GREY_B,
        )
        manifold_def.next_to(manifold_word, DOWN, buff=0.5)
        self.play(FadeIn(manifold_def), run_time=1)
        self.wait(reading_time(
            "A topological space that locally resembles Euclidean space "
            "Near each point the data looks flat but globally it may curve"))
        
        self.play(FadeOut(manifold_def), FadeOut(manifold_word), run_time=1)

        # === Phase 5: "Approximation" → "Approximating a Manifold" ===
        A2 = Text("A", font_size=44, color='#00A1FF', weight=BOLD)
        a2_full = Text("pproximation", font_size=36, color=WHITE)
        approx_word = VGroup(A2, a2_full).arrange(RIGHT, buff=0.08)
        approx_word.move_to(UP * 1.5)

        self.play(Write(approx_word), run_time=0.8)

        approx_sub = Text("Approximating a Manifold", font_size=28, color=GREY_B)
        approx_sub.next_to(approx_word, DOWN, buff=0.4)
        self.play(Write(approx_sub), run_time=1)
        self.wait(2)

        # === Phase 6: "Projection" appears ===
        P2 = Text("P", font_size=44, color='#00A1FF', weight=BOLD)
        p2_full = Text("rojection", font_size=36, color=WHITE)
        proj_word = VGroup(P2, p2_full).arrange(RIGHT, buff=0.08)
        proj_word.next_to(approx_sub, DOWN, buff=0.5)

        self.play(Write(proj_word), run_time=0.8)
        self.wait(3)

        # === Phase 7: Fade to paper citation ===
        self.play(
            FadeOut(approx_word), FadeOut(approx_sub), FadeOut(proj_word),
            run_time=1.5,
        )

        # Paper citation:
        cite_authors = Text(
            "Leland McInnes, John Healy, James Melville",
            font_size=22, color=WHITE,
        )
        cite_title = Text(
            '"UMAP: Uniform Manifold Approximation\n'
            'and Projection for Dimension Reduction"',
            font_size=20, color='#00A1FF',
        )
        cite_venue = Text(
            "arXiv:1802.03426, 2018",
            font_size=18, color=GREY,
        )

        citation = VGroup(cite_authors, cite_title, cite_venue).arrange(DOWN, buff=0.3)
        citation.move_to(ORIGIN)

        self.play(FadeIn(citation), run_time=1.5)
        self.wait(reading_time("McInnes Healy Melville UMAP Uniform Manifold Approximation Projection"))

        self.play(FadeOut(citation), run_time=1.5)
