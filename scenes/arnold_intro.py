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

        self.play(FadeOut(cover), FadeOut(citation), run_time=1.5)
