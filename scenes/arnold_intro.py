"""
Segment: Arnol'd's Catastrophe Theory — book cover + Fig 1 + Fig 2.

Shows the book cover with citation, then transitions to
Arnold Figure 1 (sphere projection) and Figure 2 (the fold).
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from ruach_manim import text_stack, reading_time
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

        # Mixed-size block via ruach_manim.text_stack — per-line pitch
        # proportional to each line's own font size (code_block's fixed
        # pitch is for code; citations want proportional leading).
        citation = text_stack([
            ("Vladimir I. Arnol'd", {'font_size': 24, 'color': WHITE}),
            ("Catastrophe Theory", {'font_size': 28, 'color': '#00A1FF', 'weight': BOLD}),
            ("Third Edition", {'font_size': 18, 'color': GREY_B}),
            ("Springer-Verlag, 1992", {'font_size': 16, 'color': GREY}),
            None,
            ("Originally: Теория катастроф", {'font_size': 14, 'color': GREY_D}),
            ("Moscow, 1983", {'font_size': 14, 'color': GREY_D}),
        ], x_left=1.2, y_top=2.0)

        self.play(FadeIn(cover), run_time=1.5)
        self.play(FadeIn(citation), run_time=1.5)
        self.wait(reading_time("Vladimir Arnol'd Catastrophe Theory Third Edition Springer"))

        self.play(FadeOut(cover), FadeOut(citation), run_time=1.5)
