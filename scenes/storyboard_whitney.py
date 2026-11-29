"""
Storyboard animation — Whitney's survey of singularity theory.

The n×m lattice (14×10) forms, then:
1. Blue contour around m=1 column → Morse 1931 citation
2. Purple line traces upward like a snake game → Whitney 1934
3. Orange dots appear → Whitney 1944
4. Caption fades in at top

Reference: Whitney 1955, paragraphs 3-8 of the Introduction.
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from ruach_manim import reading_time
from manim import *
import numpy as np


class StoryboardWhitney(Scene):
    """Whitney's survey of singularity theory — animated storyboard."""

    def construct(self):
        N_COLS = 14  # n (feature dimensions)
        N_ROWS = 10  # m (mapping dimensions)
        DOT_SPACING = 0.45
        DOT_RADIUS = 0.04

        # Center the lattice:
        x_offset = -(N_COLS - 1) * DOT_SPACING / 2
        y_offset = -(N_ROWS - 1) * DOT_SPACING / 2

        def grid_pos(col, row):
            return np.array([x_offset + col * DOT_SPACING,
                             y_offset + row * DOT_SPACING, 0])

        # ═══════════════════════════════════════════════════
        # Phase 1: Lattice points spread out
        # ═══════════════════════════════════════════════════

        dots = VGroup()
        for row in range(N_ROWS):
            for col in range(N_COLS):
                dot = Dot(grid_pos(col, row), radius=DOT_RADIUS, color=WHITE)
                dot.set_opacity(0.6)
                dots.add(dot)

        # Column labels (n) at the top:
        col_labels = VGroup()
        for col in range(N_COLS):
            label = Text(str(col + 1), font_size=14, color=GREY)
            label.move_to(grid_pos(col, N_ROWS) + UP * 0.15)
            col_labels.add(label)

        # Row labels (m) on the right:
        row_labels = VGroup()
        for row in range(N_ROWS):
            label = Text(str(row + 1), font_size=14, color=GREY)
            label.move_to(grid_pos(N_COLS, row) + RIGHT * 0.15)
            row_labels.add(label)

        self.play(Create(dots), run_time=2)
        self.play(Create(col_labels), Create(row_labels), run_time=1)
        self.wait(0.5)

        # ═══════════════════════════════════════════════════
        # Phase 2: Blue contour around m=1 column
        # → "M. Morse 1931"
        # ═══════════════════════════════════════════════════

        # m=1 means the first column (col=0) — real-valued functions
        # Draw a rounded rectangle around the m=1 column:
        col0_top = grid_pos(0, N_ROWS - 1) + UP * 0.2 + LEFT * 0.15
        col0_bot = grid_pos(0, 0) + DOWN * 0.2 + RIGHT * 0.15
        col0_width = 0.5
        col0_height = (N_ROWS - 1) * DOT_SPACING + 0.5

        blue_contour = RoundedRectangle(
            corner_radius=0.15,
            width=col0_width,
            height=col0_height,
            color='#00A1FF',
            stroke_width=2.5,
            fill_opacity=0.08,
            fill_color='#00A1FF',
        )
        blue_contour.move_to(grid_pos(0, (N_ROWS - 1) / 2))

        self.play(Create(blue_contour), run_time=1.5)

        # Citation with curvy connector:
        morse_cite = VGroup(
            Text("(a)", font_size=16, color='#00A1FF'),
            Text("M. Morse, 1931", font_size=14, color='#00A1FF'),
            MathTex(r"\text{Critical points of a function of } n \text{ variables}",
                    font_size=20, color='#00A1FF'),
        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        morse_cite.next_to(blue_contour, LEFT, buff=0.6)
        morse_cite.shift(DOWN * 0.5)

        # Curvy connector line:
        connector_morse = CubicBezier(
            blue_contour.get_left(),
            blue_contour.get_left() + LEFT * 0.3,
            morse_cite.get_right() + RIGHT * 0.3,
            morse_cite.get_right(),
            color='#00A1FF',
            stroke_width=1.5,
        )

        self.play(Create(connector_morse), Write(morse_cite), run_time=2)
        self.wait(reading_time("M. Morse 1931 critical points"))

        # ═══════════════════════════════════════════════════
        # Phase 3: Purple line traces upward (snake game)
        # → "H. Whitney 1934"
        # ═══════════════════════════════════════════════════

        # The purple line starts at row 0 and grows upward
        # through m=2n, tracing Whitney's 1934 result:
        # "f with no singular points" for m >= 2n

        # Build the snake path: start at (col=1, row=0), go up,
        # jog right at certain rows (like the storyboard sketch):
        snake_points = []
        # Go up through columns 1-2, jogging:
        for row in range(N_ROWS):
            col = 1 + (row % 3) * 0.3  # slight jog
            snake_points.append(grid_pos(col, row))

        purple_snake = VMobject(stroke_color='#f032e6', stroke_width=2.5)
        purple_snake.set_points_smoothly(snake_points)

        # Animate it growing:
        self.play(Create(purple_snake), run_time=3, rate_func=linear)

        # Citation:
        whitney34_cite = VGroup(
            Text("(b)", font_size=16, color='#f032e6'),
            Text("H. Whitney, 1934", font_size=14, color='#f032e6'),
            MathTex(r"f \text{ with no singular points, } m = 2n",
                    font_size=20, color='#f032e6'),
        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        whitney34_cite.next_to(purple_snake, LEFT, buff=0.3)
        whitney34_cite.shift(UP * 1.0)

        self.play(Write(whitney34_cite), run_time=1.5)
        self.wait(reading_time("H. Whitney 1934 no singular points"))

        # ═══════════════════════════════════════════════════
        # Phase 4: Orange dots appear → "H. Whitney 1944"
        # ═══════════════════════════════════════════════════

        # Orange dots at specific lattice points where
        # Whitney's 1944 result applies (isolated singular points, m=4n-1):
        orange_positions = [
            (3, 2), (4, 3), (5, 4), (6, 5), (7, 3),
        ]

        orange_dots = VGroup()
        for col, row in orange_positions:
            dot = Dot(grid_pos(col, row), radius=DOT_RADIUS * 2,
                      color='#FF5C00', fill_opacity=0.9)
            orange_dots.add(dot)

        self.play(Create(orange_dots), run_time=1.5)

        # Citation:
        whitney44_cite = VGroup(
            Text("(c)", font_size=16, color='#FF5C00'),
            Text("H. Whitney, 1944", font_size=14, color='#FF5C00'),
            MathTex(r"f \text{ with isolated singular pts, } m = 4n - 1",
                    font_size=20, color='#FF5C00'),
        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        whitney44_cite.next_to(orange_dots, LEFT, buff=0.5)
        whitney44_cite.shift(DOWN * 0.5)

        self.play(Write(whitney44_cite), run_time=1.5)
        self.wait(reading_time("H. Whitney 1944 isolated singular points"))

        # ═══════════════════════════════════════════════════
        # Phase 5: Caption fades in at top
        # ═══════════════════════════════════════════════════

        caption = Text(
            "H. Whitney's Survey of Singularity Theory\n"
            "for Mappings of Euclidean Spaces\n"
            "Whitney 1955, ¶3–8",
            font_size=22, color=WHITE,
        )
        caption.to_edge(UP, buff=0.3)

        self.play(FadeIn(caption), run_time=2)
        self.wait(reading_time("Whitney's Survey of Singularity Theory for Mappings"))

        self.wait(2)
