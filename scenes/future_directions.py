"""
Segment: FSK/FM entropy analysis + Future Directions.

Shows the FSK/FM directional entropy 2×2 plot, then
transitions to a future directions text frame.
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from ruach_manim import reading_time
from manim import *
import numpy as np


class FutureDirections(Scene):
    """FSK/FM entropy → Future Directions."""

    def construct(self):
        PLOTS = '/home/heath/Ruach-Tov/research/Modulation/datasets'

        # === FSK/FM entropy 2×2 ===
        entropy_img = ImageMobject(f'{PLOTS}/fsk_fm_directional_entropy_hist.png')
        entropy_img.scale_to_fit_width(13)
        self.play(FadeIn(entropy_img), run_time=1.5)
        self.wait(12)  # linger while voice-over discusses
        self.play(FadeOut(entropy_img), run_time=1)

        # === Future Directions ===
        title = Text("Future Directions", font_size=36, color=WHITE, weight=BOLD)
        title.to_edge(UP, buff=0.8)
        self.play(Write(title), run_time=1)
        self.wait(0.5)

        bullet1 = VGroup(
            Text("•", font_size=24, color='#00A1FF'),
            MathTex(
                r"\text{Applying } J_\Delta \text{ to other dimension reductions:}",
                font_size=28, color=WHITE,
            ),
        ).arrange(RIGHT, buff=0.2)

        methods = Text("t-SNE,  TriMAP,  PacMAP", font_size=24, color='#00A1FF')

        bullet2 = VGroup(
            Text("•", font_size=24, color='#00A1FF'),
            Text("Can the local entropy of the principal component", font_size=24, color=WHITE),
        ).arrange(RIGHT, buff=0.2)
        bullet2b = Text("index be used toward locating closed surfaces", font_size=24, color=WHITE)
        bullet2c = Text("in feature space?", font_size=24, color=WHITE)

        bullet3 = VGroup(
            Text("•", font_size=24, color='#00A1FF'),
            Text("Can we use the analysis methods of", font_size=24, color=WHITE),
        ).arrange(RIGHT, buff=0.2)
        bullet3b = Text("Arnol'd, Whitney, Morse, et al.", font_size=24, color='#00A1FF')
        bullet3c = Text("to further interpret projections", font_size=24, color=WHITE)
        bullet3d = Text("used for machine learning?", font_size=24, color=WHITE)

        # Position explicitly:
        bullet1.next_to(title, DOWN, buff=0.7)
        bullet1.align_to(LEFT * 5, LEFT)
        methods.next_to(bullet1, DOWN, buff=0.15)
        methods.shift(RIGHT * 0.5)

        bullet2.next_to(methods, DOWN, buff=0.5)
        bullet2.align_to(bullet1, LEFT)
        bullet2b.next_to(bullet2, DOWN, buff=0.1)
        bullet2b.align_to(bullet2[1], LEFT)
        bullet2c.next_to(bullet2b, DOWN, buff=0.1)
        bullet2c.align_to(bullet2[1], LEFT)

        bullet3.next_to(bullet2c, DOWN, buff=0.5)
        bullet3.align_to(bullet1, LEFT)
        bullet3b.next_to(bullet3, DOWN, buff=0.1)
        bullet3b.align_to(bullet3[1], LEFT)
        bullet3c.next_to(bullet3b, DOWN, buff=0.1)
        bullet3c.align_to(bullet3[1], LEFT)
        bullet3d.next_to(bullet3c, DOWN, buff=0.1)
        bullet3d.align_to(bullet3[1], LEFT)

        # Reveal bullets one at a time:
        self.play(FadeIn(bullet1), run_time=0.8)
        self.play(FadeIn(methods), run_time=0.5)
        self.wait(2)

        self.play(FadeIn(bullet2), FadeIn(bullet2b), FadeIn(bullet2c), run_time=1)
        self.wait(3)

        self.play(FadeIn(bullet3), FadeIn(bullet3b),
                  FadeIn(bullet3c), FadeIn(bullet3d), run_time=1)
        self.wait(5)

        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)
