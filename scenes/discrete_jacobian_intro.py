"""
Segment: Presenting the Discrete Jacobian J_Δ method.

Shows the pseudocode for computing the approximate discrete Jacobian,
then transitions to the eigenspectrum visualization.
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from ruach_manim import reading_time, code_block
from manim import *
import numpy as np


class DiscreteJacobian(Scene):
    """Present the J_Δ computation method."""

    def construct(self):
        # === Title ===
        title = Text("Approximating the Discrete Jacobian", font_size=32, color=WHITE)
        subtitle = MathTex(r"J_\Delta \approx \frac{\Delta(\mathrm{UMAP})}{\Delta(\mathrm{features})}",
                           font_size=40, color='#00A1FF')
        title.move_to(UP * 2.5)
        subtitle.move_to(UP * 0.5)  # visual center

        self.play(Write(title), run_time=1)
        self.play(Write(subtitle), run_time=1)
        self.wait(2)

        # Matrix expansion — the 2×3 Jacobian for a 3D→2D mapping:
        matrix_eq = MathTex(
            r"J_\Delta \approx \begin{bmatrix}"
            r"\frac{\Delta u_0}{\Delta x_0} & \frac{\Delta u_0}{\Delta x_1} & \frac{\Delta u_0}{\Delta x_2} \\[12pt]"
            r"\frac{\Delta u_1}{\Delta x_0} & \frac{\Delta u_1}{\Delta x_1} & \frac{\Delta u_1}{\Delta x_2}"
            r"\end{bmatrix}",
            font_size=32, color='#00A1FF',
        )
        matrix_eq.move_to(DOWN * 1.8)

        self.play(FadeIn(matrix_eq), run_time=1.5)
        self.wait(reading_time("Jacobian matrix two by three partial derivatives"))

        self.play(FadeOut(title), FadeOut(subtitle), FadeOut(matrix_eq), run_time=1)

        # === Pseudocode ===
        # Fixed-pitch typesetting via ruach_manim.code_block — arrange(DOWN)
        # spaces glyph BOUNDING BOXES (heights vary 0.12-0.22 with content at
        # fs=16) so baselines wobble/overlap, and Text('') spacers have zero
        # height. code_block places lines at terminal-style fixed pitch,
        # None = blank line, and preserves indentation (Text drops leading
        # whitespace; the helper converts it to x-offset).
        code_group = code_block([
            ("# For each point p in the UMAP embedding:", {'font_size': 14, 'color': GREY_B}),
            ("delta = zeros(n_features, 2)", {'color': WHITE}),
            None,
            ("for neighbor in nearest(p, k=20):", {'color': '#00A1FF'}),
            ("    df = neighbor.features - p.features", {'color': WHITE}),
            ("    du = neighbor.umap    - p.umap", {'color': WHITE}),
            ("    w  = 1 / distance(neighbor, p)", {'font_size': 14, 'color': GREY_B}),
            ("    delta += w * outer(du, df)", {'color': WHITE}),
            None,
            ("J_delta = delta / sum(weights)", {'color': '#FF5C00'}),
        ], font_size=16, x_left=-3.2, y_top=1.6)

        # Reveal line by line (code_block returns only real lines):
        for mob in code_group:
            self.play(FadeIn(mob), run_time=0.4)

        self.wait(3)

        # === Annotation: what J_Δ gives us ===
        annotation = VGroup(
            MathTex(r"J_\Delta", r"\text{ is a }", r"(2 \times n_\text{features})",
                    r"\text{ matrix at each point}", font_size=28, color=GREY_B),
            Text("It tells us: how does UMAP respond", font_size=18, color=WHITE, font='sans-serif'),
            Text("to changes in each feature dimension?", font_size=18, color=WHITE, font='sans-serif'),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        annotation.next_to(code_group, DOWN, buff=0.5, aligned_edge=LEFT)

        self.play(FadeIn(annotation), run_time=1)
        self.wait(reading_time("J delta is a 2 by n features matrix at each point "
                               "how does UMAP respond to changes in each feature dimension"))

        self.play(FadeOut(code_group), FadeOut(annotation), run_time=1)

        # === Metric tensor G ===
        metric_title = MathTex(
            r"\text{From } J_\Delta \text{ we derive the metric tensor:}",
            font_size=36, color=WHITE,
        )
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
        self.wait(12)  # hold for voice-over about eigenspectrum

        self.play(FadeOut(jac_img), run_time=1.5)
