"""
CS576 Presentation -- Cognitive SDRx: Evaluating UMAP as a Projection.

10-minute presentation for CS576 Machine Learning, Fall 2026.
Purdue University Fort Wayne. Team P7, Heath Hunnicutt.

Sections:
  1. Title sequence (title -> subtitle -> morph)
  2. Keyfob waterfall
  3. FSK/FM UMAP embedding with keyfob projection
  4. Cube vs Open Box directional decomposition
  
Voice-over timestamps will be synchronized after recording.
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from manim import *
import numpy as np


class CS576Presentation(Scene):
    """Full CS576 presentation -- black background, voice-over synced."""

    def construct(self):
        # ===================================================
        # SECTION 1: Title Sequence
        # ===================================================

        title = Text("Cognitive SDRx", font_size=42, color=WHITE)
        subtitle1 = Text("Automatic Modulation Classification\nfor Radio Signals",
                         font_size=24, color=GREY_B)
        subtitle1.next_to(title, DOWN, buff=0.4)
        
        team = Text("Team P7. Heath Hunnicutt", font_size=20, color=GREY)
        course = Text("CS576 -- Machine Learning -- Fall 2026", font_size=18, color=GREY)
        university = Text("Purdue University Fort Wayne", font_size=18, color=GREY)
        
        credits = VGroup(team, course, university).arrange(DOWN, buff=0.15)
        credits.next_to(subtitle1, DOWN, buff=0.6)

        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle1), run_time=1)
        self.play(FadeIn(credits), run_time=1)
        self.wait(3)  # hold for voice-over intro

        # Fade out title, replace with new title:
        self.play(FadeOut(title), FadeOut(subtitle1), FadeOut(credits), run_time=1)

        title2 = Text("Evaluating UMAP for Dimensional Reduction\nin a Classifier",
                       font_size=32, color=WHITE)
        self.play(Write(title2), run_time=1.5)
        self.wait(2)

        # Morph into the refined title:
        title3 = Text("Evaluating UMAP as a\nProjection onto the Plane",
                       font_size=32, color=WHITE)
        self.play(Transform(title2, title3), run_time=2)
        self.wait(3)  # voice-over: "My machine-learning project..."

        self.play(FadeOut(title2), run_time=1)

        # ===================================================
        # SECTION 2: Keyfob Waterfall -- actual SDR capture
        # ===================================================

        # Show the actual keyfob SAW transient spectrogram:
        MODULATION = '/home/heath/Ruach-Tov/research/Modulation/datasets'
        
        waterfall_img = ImageMobject(f'{MODULATION}/farmstead_keyfob_saw_transient.png')
        waterfall_img.scale_to_fit_width(13)
        
        self.play(FadeIn(waterfall_img), run_time=1.5)
        self.wait(6)  # voice-over: "$35 USB SDR, frequency waterfall, FSK chips..."

        # Fade to the burst structure view:
        burst_img = ImageMobject(f'{MODULATION}/farmstead_keyfob_burst_structure.png')
        burst_img.scale_to_fit_width(13)
        
        self.play(FadeOut(waterfall_img), FadeIn(burst_img), run_time=1.5)
        self.wait(4)  # voice-over: "This signal is digital"

        self.play(FadeOut(burst_img), run_time=1)

        # SECTION 3: Pipeline diagram -- PCA swaps to UMAP

        PLOTS = '/home/heath/Ruach-Tov/research/Modulation/datasets'

        # Data -> PCA -> MLP (the original pipeline):
        box_data = Rectangle(width=2, height=0.8, color=WHITE, stroke_width=2)
        box_pca = Rectangle(width=2, height=0.8, color='#00A1FF', stroke_width=2)
        box_mlp = Rectangle(width=2, height=0.8, color=WHITE, stroke_width=2)

        txt_data = Text("Data", font_size=22, color=WHITE)
        txt_pca = Text("PCA", font_size=22, color='#00A1FF')
        txt_mlp = Text("MLP", font_size=22, color=WHITE)

        box_data.move_to(LEFT * 4 + UP * 1)
        box_pca.move_to(ORIGIN + UP * 1)
        box_mlp.move_to(RIGHT * 4 + UP * 1)

        txt_data.move_to(box_data)
        txt_pca.move_to(box_pca)
        txt_mlp.move_to(box_mlp)

        arrow1 = Arrow(box_data.get_right(), box_pca.get_left(), buff=0.1, color=GREY)
        arrow2 = Arrow(box_pca.get_right(), box_mlp.get_left(), buff=0.1, color=GREY)

        pipeline1 = VGroup(box_data, txt_data, arrow1, box_pca, txt_pca, arrow2, box_mlp, txt_mlp)

        self.play(FadeIn(pipeline1), run_time=1.5)
        self.wait(2)

        # Morph PCA -> UMAP:
        box_umap = Rectangle(width=2, height=0.8, color='#FF5C00', stroke_width=2)
        txt_umap = Text("UMAP", font_size=22, color='#FF5C00')
        box_umap.move_to(ORIGIN + UP * 1)
        txt_umap.move_to(box_umap)

        self.play(
            Transform(box_pca, box_umap),
            Transform(txt_pca, txt_umap),
            run_time=1.5,
        )
        self.wait(2)

        # Fade pipeline up:
        self.play(pipeline1.animate.shift(UP * 2).set_opacity(0.3), run_time=1)

        # Second diagram: strange attractor -> UMAP -> 2D plane:
        attractor_points = []
        t_vals = np.linspace(0, 20, 300)
        for t in t_vals:
            x = np.sin(t * 1.1) * 1.2 + np.sin(t * 0.7) * 0.5
            y = np.cos(t * 0.8) * 1.0 + np.sin(t * 1.3) * 0.4
            attractor_points.append(np.array([x - 4, y - 1.5, 0]))

        attractor = VMobject(stroke_color='#00A1FF', stroke_width=1.5, stroke_opacity=0.6)
        attractor.set_points_smoothly(attractor_points)

        label_14d = Text("14-D features", font_size=18, color='#00A1FF')
        label_14d.next_to(attractor, DOWN, buff=0.3)

        umap_box = Rectangle(width=2, height=1, color='#FF5C00', stroke_width=2)
        umap_label = Text("UMAP", font_size=24, color='#FF5C00')
        umap_box.move_to(ORIGIN + DOWN * 1.5)
        umap_label.move_to(umap_box)

        plane_rect = Rectangle(width=2.5, height=2, color=GREY, stroke_width=1)
        plane_rect.move_to(RIGHT * 4 + DOWN * 1.5)
        label_2d = Text("2-D plane", font_size=18, color=GREY_B)
        label_2d.next_to(plane_rect, DOWN, buff=0.2)

        arrow_in = Arrow(LEFT * 2.5 + DOWN * 1.5, umap_box.get_left(), buff=0.1, color=GREY)
        arrow_out = Arrow(umap_box.get_right(), plane_rect.get_left(), buff=0.1, color=GREY)

        self.play(Create(attractor), Write(label_14d), run_time=1.5)
        self.play(FadeIn(umap_box), Write(umap_label), run_time=0.8)
        self.play(Create(arrow_in), Create(arrow_out),
                  FadeIn(plane_rect), Write(label_2d), run_time=1)
        self.wait(3)

        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)

