"""
Segment: Presenting the Discrete Jacobian J_Δ method.

Shows the pseudocode for computing the approximate discrete Jacobian,
then transitions to the eigenspectrum visualization.
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from ruach_manim import reading_time
from manim import *
import numpy as np


class DiscreteJacobian(Scene):
    """Present the J_Δ computation method."""

    def construct(self):
        # === Title ===
        title = Text("Approximating the Discrete Jacobian", font_size=32, color=WHITE)
        subtitle = MathTex(r"J_\Delta \approx \frac{\Delta(\mathrm{UMAP})}{\Delta(\mathrm{features})}",
                           font_size=36, color='#00A1FF')
        subtitle.next_to(title, DOWN, buff=0.4)

        self.play(Write(title), run_time=1)
        self.play(Write(subtitle), run_time=1)
        self.wait(reading_time("Approximating the Discrete Jacobian"))
        self.play(FadeOut(title), FadeOut(subtitle), run_time=1)

        # === Pseudocode ===
        code_group = VGroup(
            Text("# For each point p in the UMAP embedding:", font_size=14, color=GREY_B, font="Monospace"),
            Text("delta = zeros(n_features, 2)", font_size=16, color=WHITE, font="Monospace"),
            Text("", font_size=4),
            Text("for neighbor in nearest(p, k=20):", font_size=16, color='#00A1FF', font="Monospace"),
            Text("    df = neighbor.features - p.features", font_size=16, color=WHITE, font="Monospace"),
            Text("    du = neighbor.umap    - p.umap", font_size=16, color=WHITE, font="Monospace"),
            Text("    w  = 1 / distance(neighbor, p)", font_size=14, color=GREY_B, font="Monospace"),
            Text("    delta += w * outer(du, df)", font_size=16, color=WHITE, font="Monospace"),
            Text("", font_size=4),
            Text("J_delta = delta / sum(weights)", font_size=16, color='#FF5C00', font="Monospace"),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        code_group.move_to(LEFT * 0.5 + UP * 0.3)

        # Reveal line by line:
        for mob in code_group:
            if hasattr(mob, 'text') and mob.text.strip():
                self.play(FadeIn(mob), run_time=0.4)
            else:
                self.add(mob)

        self.wait(3)

        # === Annotation: what J_Δ gives us ===
        annotation = VGroup(
            Text("J_Δ is a (2 × n_features) matrix at each point", font_size=18, color=GREY_B),
            Text("It tells us: how does UMAP respond", font_size=18, color=WHITE),
            Text("to changes in each feature dimension?", font_size=18, color=WHITE),
        ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        annotation.next_to(code_group, DOWN, buff=0.5, aligned_edge=LEFT)

        self.play(FadeIn(annotation), run_time=1)
        self.wait(reading_time("J delta is a 2 by n features matrix at each point "
                               "how does UMAP respond to changes in each feature dimension"))

        self.play(FadeOut(code_group), FadeOut(annotation), run_time=1)

        # === Metric tensor G ===
        metric_title = Text("From J_Δ we derive the metric tensor:", font_size=22, color=WHITE)
        metric_eq = MathTex(r"G = J_\Delta^T \, J_\Delta", font_size=44, color='#00A1FF')
        metric_title.move_to(UP * 1.5)
        metric_eq.next_to(metric_title, DOWN, buff=0.5)

        self.play(Write(metric_title), run_time=1)
        self.play(Write(metric_eq), run_time=1)
        self.wait(2)

        # Eigenvalues:
        eigen_lines = VGroup(
            MathTex(r"\lambda_{min}, \lambda_{max} = \text{eigenvalues}(G)", font_size=28, color=WHITE),
            Text(" ", font_size=8),
            VGroup(
                MathTex(r"\det(G) = \lambda_{min} \cdot \lambda_{max}", font_size=22, color=GREY_B),
                Text("   area distortion", font_size=16, color=GREY),
            ).arrange(RIGHT, buff=0.3),
            VGroup(
                MathTex(r"\kappa(G) = \lambda_{max} / \lambda_{min}", font_size=22, color=GREY_B),
                Text("   anisotropy", font_size=16, color=GREY),
            ).arrange(RIGHT, buff=0.3),
            VGroup(
                MathTex(r"\| J_\Delta \|_F", font_size=22, color=GREY_B),
                Text("   total sensitivity", font_size=16, color=GREY),
            ).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        eigen_lines.next_to(metric_eq, DOWN, buff=0.5)

        self.play(FadeIn(eigen_lines), run_time=2)
        self.wait(reading_time("eigenvalues of G determinant area distortion "
                               "condition number anisotropy Frobenius norm total sensitivity"))

        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)

        # === Transition: show J_Δ applied to our data ===
        PLOTS = '/home/heath/Ruach-Tov/research/Modulation/datasets'

        transition = Text("Applied to our FSK/FM projection (seed=42):",
                          font_size=24, color=WHITE)
        self.play(Write(transition), run_time=1)
        self.wait(1)
        self.play(FadeOut(transition), run_time=0.5)

        # Show the 6-panel Jacobian analysis:
        jac_img = ImageMobject(f'{PLOTS}/fsk_fm_jacobian_6panel.png')
        jac_img.scale_to_fit_width(13)
        self.play(FadeIn(jac_img), run_time=1.5)
        self.wait(8)  # hold for voice-over about eigenspectrum

        self.play(FadeOut(jac_img), run_time=1.5)
