"""Segment: Mammoth transversality seed=8 — blue surjective + orange rank loss."""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from manim import *

class MammothTransversality(Scene):
    def construct(self):
        MAMMOTH = '/home/heath/Ruach-Tov/research/Modulation/datasets/mammoth'
        img = ImageMobject(f'{MAMMOTH}/mammoth_transversality_seed8.png')
        img.scale_to_fit_height(7)
        self.play(FadeIn(img), run_time=1.5)
        self.wait(8)
        self.play(FadeOut(img), run_time=1.5)
