"""
CS576 Presentation — Cognitive SDRx: Evaluating UMAP as a Projection.

10-minute presentation for CS576 Machine Learning, Fall 2026.
Purdue University Fort Wayne. Team P7, Heath Hunnicutt.

Sections:
  1. Title sequence (title → subtitle → morph)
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
    """Full CS576 presentation — black background, voice-over synced."""

    def construct(self):
        # ═══════════════════════════════════════════════════
        # SECTION 1: Title Sequence
        # ═══════════════════════════════════════════════════

        title = Text("Cognitive SDRx", font_size=42, color=WHITE)
        subtitle1 = Text("Automatic Modulation Classification\nfor Radio Signals",
                         font_size=24, color=GREY_B)
        subtitle1.next_to(title, DOWN, buff=0.4)
        
        team = Text("Team P7. Heath Hunnicutt", font_size=20, color=GREY)
        course = Text("CS576 — Machine Learning — Fall 2026", font_size=18, color=GREY)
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

        # ═══════════════════════════════════════════════════
        # SECTION 2: Keyfob Waterfall
        # (placeholder — will insert actual waterfall image)
        # ═══════════════════════════════════════════════════

        waterfall_label = Text("Frequency Waterfall — Keyfob FSK Signal",
                               font_size=24, color='#00A1FF')
        waterfall_label.to_edge(UP, buff=0.5)
        self.play(Write(waterfall_label), run_time=1)

        # Placeholder: generate a simple FSK waterfall visualization
        # Two horizontal frequency lines (like TTL logic trace):
        axes = Axes(
            x_range=[0, 10, 1], y_range=[-1.5, 1.5, 0.5],
            x_length=10, y_length=4,
            axis_config={"include_tip": False, "stroke_width": 1, "stroke_color": GREY_D},
        )
        axes.shift(DOWN * 0.3)
        
        x_label = Text("time →", font_size=14, color=GREY).next_to(axes, DOWN)
        y_label = Text("freq", font_size=14, color=GREY).next_to(axes, LEFT)

        # FSK: switching between two frequencies
        np.random.seed(42)
        bits = np.random.randint(0, 2, 40)
        
        fsk_points_high = []
        fsk_points_low = []
        for i, bit in enumerate(bits):
            t0 = i * 0.25
            t1 = (i + 1) * 0.25
            if bit == 1:
                fsk_points_high.extend([axes.c2p(t0, 0.8), axes.c2p(t1, 0.8)])
                fsk_points_low.extend([axes.c2p(t0, -0.8), axes.c2p(t0, -0.8)])
            else:
                fsk_points_high.extend([axes.c2p(t0, 0.8), axes.c2p(t0, 0.8)])
                fsk_points_low.extend([axes.c2p(t0, -0.8), axes.c2p(t1, -0.8)])

        # Draw as bright segments:
        for points, color in [(fsk_points_high, '#FF5C00'), (fsk_points_low, '#00A1FF')]:
            for j in range(0, len(points) - 1, 2):
                seg = Line(points[j], points[j+1], color=color, stroke_width=3, stroke_opacity=0.8)
                self.add(seg)

        self.play(Create(axes), Write(x_label), Write(y_label), run_time=1)
        
        freq_high = Text("f₁", font_size=16, color='#FF5C00').next_to(axes.c2p(0, 0.8), LEFT)
        freq_low = Text("f₂", font_size=16, color='#00A1FF').next_to(axes.c2p(0, -0.8), LEFT)
        self.play(Write(freq_high), Write(freq_low))
        
        caption = Text("$35 USB Software Defined Radio — digital FSK keyfob signal",
                       font_size=16, color=GREY)
        caption.to_edge(DOWN, buff=0.3)
        self.play(Write(caption))
        
        self.wait(6)  # voice-over about keyfob

        # Fade waterfall:
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)

        # ═══════════════════════════════════════════════════
        # SECTION 3: FSK/FM UMAP Embedding
        # (placeholder — will insert actual UMAP plot image)
        # ═══════════════════════════════════════════════════

        umap_title = Text("FSK/FM UMAP Embedding — 8 Modulation Classes",
                          font_size=24, color=WHITE)
        umap_title.to_edge(UP, buff=0.3)
        self.play(Write(umap_title), run_time=1)
        
        # Placeholder text for where the UMAP plot will be:
        placeholder = Text("[UMAP 8-class embedding\nwith keyfob samples projecting]",
                          font_size=20, color=GREY_D)
        self.play(FadeIn(placeholder))
        
        self.wait(15)  # voice-over about UMAP embedding, keyfob projection, spoiler

        self.play(FadeOut(umap_title), FadeOut(placeholder), run_time=1)

        # ═══════════════════════════════════════════════════
        # SECTION 4: Cube vs Open Box — the key result
        # (placeholder — will insert actual comparison image)
        # ═══════════════════════════════════════════════════

        result_title = Text("Key Result: Topology Determines Projection Quality",
                           font_size=26, color=WHITE)
        result_title.to_edge(UP, buff=0.3)
        self.play(Write(result_title), run_time=1.5)

        # Placeholder:
        placeholder2 = Text("[2×4 panel: Closed Cube vs Open Box\n"
                           "face colors | ∂u₀/∂xₖ | ∂u₁/∂xₖ | κ(G)]",
                           font_size=18, color=GREY_D)
        self.play(FadeIn(placeholder2))

        caption2 = Text("Smooth mappings have smooth heatmaps of principal components.\n"
                        "The heatmap derives from our approximate discrete Jacobian J_Δ.",
                        font_size=16, color=YELLOW)
        caption2.to_edge(DOWN, buff=0.3)
        self.play(Write(caption2))

        self.wait(10)  # voice-over about key result

        # Final fade:
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=2)
        
        # ═══════════════════════════════════════════════════
        # END CARD
        # ═══════════════════════════════════════════════════
        
        end1 = Text("Thank you", font_size=36, color=WHITE)
        end2 = Text("CS576 — Fall 2026", font_size=20, color=GREY)
        end2.next_to(end1, DOWN, buff=0.3)
        
        self.play(Write(end1), FadeIn(end2), run_time=1.5)
        self.wait(3)
