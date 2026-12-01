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
        self.play(FadeOut(question), run_time=0.8)

        # === Phase 1b: Paper citation (immediately after question) ===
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
        self.wait(reading_time("McInnes Healy Melville UMAP Uniform Manifold Approximation Projection for Dimension Reduction"))

        cite_count = Text("14,500+ citations", font_size=20, color=GREY)
        cite_count.next_to(cite_venue, DOWN, buff=0.3)
        self.play(FadeIn(cite_count), run_time=0.5)
        self.wait(1.5)
        self.play(FadeOut(citation), FadeOut(cite_count), run_time=1)

        # === Phase 2: Arrange vertically, expand acronym ===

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

        self.play(Write(u_full), run_time=0.35)
        self.play(Write(m_full), run_time=0.35)
        self.play(Write(a_full), run_time=0.35)
        self.play(Write(p_full), run_time=0.35)
        self.wait(1.4)

        # === Phase 3: Fade all except "Uniform", show definition ===
        # Keep U + u_full IN PLACE (where they are in the acronym layout)
        self.play(
            FadeOut(M), FadeOut(m_full),
            FadeOut(A), FadeOut(a_full),
            FadeOut(P), FadeOut(p_full),
            run_time=1,
        )

        # U and u_full stay exactly where they are — no movement
        uniform_def = Text(
            '"UMAP constructs a fuzzy topological representation\n'
            'by assuming the data is uniformly distributed\n'
            'on a Riemannian manifold."',
            font_size=20, color=GREY_B,
        )
        uniform_def.next_to(u_full, RIGHT, buff=0.5)
        self.play(FadeIn(uniform_def), run_time=1)
        self.wait(reading_time(
            "UMAP constructs a fuzzy topological representation "
            "by assuming the data is uniformly distributed "
            "on a Riemannian manifold"))
        
        # Definition fades, word STAYS:
        self.play(FadeOut(uniform_def), run_time=0.55)

        # === Phase 4: "Manifold" reappears in its original position ===
        M2 = Text("M", font_size=44, color='#00A1FF', weight=BOLD)
        m2_full = Text("anifold", font_size=36, color=WHITE)
        M2.move_to(M.get_center())
        m2_full.next_to(M2, RIGHT, buff=0.08)

        self.play(FadeIn(M2), FadeIn(m2_full), run_time=0.55)

        manifold_def = Text(
            "A topological space that locally\n"
            "resembles Euclidean space.",
            font_size=20, color=GREY_B,
        )
        manifold_def.next_to(m2_full, RIGHT, buff=0.5)
        self.play(FadeIn(manifold_def), run_time=1)
        self.wait(reading_time(
            "A topological space that locally resembles Euclidean space"))
        
        # Definition fades, word STAYS (now U and M are both visible):
        self.play(FadeOut(manifold_def), run_time=0.55)

        # === Phase 5: "Approximation" in its original position ===
        A2 = Text("A", font_size=44, color='#00A1FF', weight=BOLD)
        a2_full = Text("pproximation", font_size=36, color=WHITE)
        A2.move_to(A.get_center())
        a2_full.next_to(A2, RIGHT, buff=0.08)

        self.play(FadeIn(A2), FadeIn(a2_full), run_time=0.55)

        approx_sub = Text("Approximating a Manifold", font_size=24, color=GREY_B)
        approx_sub.next_to(a2_full, RIGHT, buff=0.5)
        self.play(Write(approx_sub), run_time=1)
        self.wait(1.4)

        # Definition fades, word STAYS (now U, M, A visible):
        self.play(FadeOut(approx_sub), run_time=0.55)

        # === Phase 6: "Projection" in its original position ===
        # Now all four words are on screen: the acronym is reconstructed
        P2 = Text("P", font_size=44, color='#00A1FF', weight=BOLD)
        p2_full = Text("rojection", font_size=36, color=WHITE)
        P2.move_to(P.get_center())
        p2_full.next_to(P2, RIGHT, buff=0.08)

        self.play(FadeIn(P2), FadeIn(p2_full), run_time=0.55)
        self.wait(0.7)

        # "for Dimension Reduction" appears below — completing the paper title:
        dim_red = Text("for Dimension Reduction", font_size=28, color=GREY_B)
        dim_red.next_to(P2, DOWN, buff=0.6)
        dim_red.shift(RIGHT * 1.5)  # center under the expanded text
        self.play(Write(dim_red), run_time=1)
        self.wait(3)  # full acronym + subtitle on screen

        # === Phase 7: Fade all ===
        self.play(
            FadeOut(U), FadeOut(u_full),
            FadeOut(M2), FadeOut(m2_full),
            FadeOut(A2), FadeOut(a2_full),
            FadeOut(P2), FadeOut(p2_full),
            FadeOut(dim_red),
            run_time=1.5,
        )
