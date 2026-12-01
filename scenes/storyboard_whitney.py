"""
Storyboard animation — Whitney's survey of singularity theory.

Lattice: n (rows 1-14, up the left) × m (columns 1-10, along bottom).
  n = feature-space dimensions (source)
  m = mapping-space dimensions (target)

Three threads:
  (a) Blue contour: m=1 column, open at top with dotted continuation
      → Morse 1931: critical points of functions of n variables
  (b) Purple line: weaves along the m=2n boundary
      → Whitney 1934: f with no singular points when m ≥ 2n
  (c) Orange dots: at m=2n-1 lattice points
      → Whitney 1944: isolated singular points when m = 4n-1

Caption: Whitney's Survey, 1955 ¶3-8
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from ruach_manim import reading_time
from manim import *
import numpy as np


class StoryboardWhitney(Scene):

    def construct(self):
        N_ROWS = 14   # n (source dimensions, up the left)
        N_COLS = 10   # m (target dimensions, along bottom)
        SP = 0.4      # spacing
        DOT_R = 0.035

        # Origin at bottom-left of lattice, shifted to center the figure:
        ox = -(N_COLS - 1) * SP / 2
        oy = -(N_ROWS - 1) * SP / 2

        def gp(m_col, n_row):
            """Grid position: m is column (0-indexed), n is row (0-indexed)."""
            return np.array([ox + m_col * SP, oy + n_row * SP, 0])

        # ═══════════════════════════════════════════════════
        # Phase 1: Lattice dots form
        # ═══════════════════════════════════════════════════

        dots = VGroup()
        for n in range(N_ROWS):
            for m in range(N_COLS):
                dot = Dot(gp(m, n), radius=DOT_R, color=WHITE)
                dot.set_opacity(0.5)
                dots.add(dot)

        # n labels up the left (1-14):
        n_labels = VGroup()
        for n in range(N_ROWS):
            label = Text(str(n + 1), font_size=13, color=GREY)
            label.next_to(gp(-1, n), LEFT, buff=0.05)
            n_labels.add(label)

        # m labels along the bottom (1-10):
        m_labels = VGroup()
        for m in range(N_COLS):
            label = Text(str(m + 1), font_size=13, color=GREY)
            label.next_to(gp(m, -1), DOWN, buff=0.05)
            m_labels.add(label)

        # Axis labels:
        n_axis = Text("n", font_size=18, color=GREY_B, slant=ITALIC)
        n_axis.next_to(gp(-1, N_ROWS // 2), LEFT, buff=0.35)
        m_axis = Text("m", font_size=18, color=GREY_B, slant=ITALIC)
        m_axis.next_to(gp(N_COLS // 2, -1), DOWN, buff=0.35)

        self.play(Create(dots), run_time=2)
        self.play(Create(n_labels), Create(m_labels),
                  Write(n_axis), Write(m_axis), run_time=1)
        self.wait(0.5)

        # ═══════════════════════════════════════════════════
        # === Title appears FIRST, before any citations ===
        caption = Text(
            "H. Whitney's Survey of Singularity Theory for Mappings of Euclidean Spaces",
            font_size=18, color=WHITE,
        )
        caption_sub = Text(
            "[Whitney 1955], paragraphs 3–8",
            font_size=16, color=GREY_B,
        )
        caption_sub.next_to(caption, DOWN, buff=0.1)
        caption_group = VGroup(caption, caption_sub)
        caption_group.to_edge(UP, buff=0.15)

        self.play(FadeIn(caption_group), run_time=1.5)
        self.wait(0.5)  # title stays on screen — reader will keep up

        # Phase 2: Blue contour around m=1 column
        # with shaded background + open top
        # → "M. Morse 1931"
        # ═══════════════════════════════════════════════════

        # Blue shaded background behind m=1 column:
        pad = 0.15
        blue_bg = Rectangle(
            width=SP * 0.8,
            height=(N_ROWS) * SP + 0.3,
            fill_color='#00A1FF', fill_opacity=0.12,
            stroke_width=0,
        )
        blue_bg.move_to(gp(0, (N_ROWS - 1) / 2) + UP * 0.15)

        # Solid contour (open top):
        bot_left = gp(0, 0) + np.array([-pad, -pad, 0])
        bot_right = gp(0, 0) + np.array([pad, -pad, 0])
        top_left = gp(0, N_ROWS - 1) + np.array([-pad, pad, 0])
        top_right = gp(0, N_ROWS - 1) + np.array([pad, pad, 0])

        blue_contour = VGroup(
            Line(bot_left, bot_right, color='#00A1FF', stroke_width=2.5),
            Line(bot_right, top_right, color='#00A1FF', stroke_width=2.5),
            Line(bot_left, top_left, color='#00A1FF', stroke_width=2.5),
        )

        # Dotted continuation:
        n15_pos = gp(0, N_ROWS) + UP * 0.1
        dotted_left = DashedLine(
            top_left, top_left + UP * SP * 1.2,
            color='#00A1FF', stroke_width=1.5, dash_length=0.06,
        )
        dotted_right = DashedLine(
            top_right, top_right + UP * SP * 1.2,
            color='#00A1FF', stroke_width=1.5, dash_length=0.06,
        )
        ghost_dot = Dot(n15_pos, radius=DOT_R, color='#00A1FF')
        ghost_dot.set_opacity(0.4)
        ellipsis = MathTex(r"\vdots", font_size=16, color='#00A1FF')
        ellipsis.next_to(n15_pos, UP, buff=0.1)

        self.play(FadeIn(blue_bg), Create(blue_contour), run_time=1.5)
        self.play(Create(dotted_left), Create(dotted_right),
                  FadeIn(ghost_dot), Write(ellipsis), run_time=1)

        # Citation with curvy connector:
        morse_cite = VGroup(
            Text("(a)", font_size=16, color='#00A1FF'),
            Text("M. Morse, 1931", font_size=14, color='#00A1FF'),
            MathTex(r"\text{Critical points of a function}", font_size=20, color='#00A1FF'),
            MathTex(r"\text{of } n \text{ variables}", font_size=20, color='#00A1FF'),
        ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        morse_cite.to_edge(LEFT, buff=0.15)
        morse_cite.shift(DOWN * 0.5)

        connector_morse = CubicBezier(
            blue_contour[2].get_center(),  # left side midpoint
            blue_contour[2].get_center() + LEFT * 0.4,
            morse_cite.get_right() + RIGHT * 0.3,
            morse_cite.get_right(),
            color='#00A1FF', stroke_width=1.5,
        )

        self.play(Create(connector_morse), Write(morse_cite), run_time=2)
        self.wait(0.5)  # short delay before purple line

        # ═══════════════════════════════════════════════════
        # Phase 3: Purple line along m = 2n boundary
        # Threading through VALLEYS between lattice points
        # Shaded background to the RIGHT (m >= 2n)
        # → "H. Whitney 1934"
        # ═══════════════════════════════════════════════════

        # m = 2n boundary as a STAIRCASE "surrogate grid line":
        # Meanders between lattice points following grid lines.
        # Points are in (m, n) coordinates (1-indexed):
        stair_coords = [
            (1.5, -1), (1.5, 0.5), (3.5, 0.5), (3.5, 1.5),
            (5.5, 1.5), (5.5, 2.5), (7.5, 2.5), (7.5, 3.5),
            (9.5, 3.5), (9.5, 4.5),
        ]
        # Convert to grid positions (0-indexed columns and rows):
        boundary_points = [gp(m - 1, n) for m, n in stair_coords]

        purple_line = VMobject(stroke_color='#f032e6', stroke_width=2.5)
        purple_line.set_points_as_corners(boundary_points)

        # Solid line ends at (9.5, 5.5) = m=10.5 on grid.
        # Dotted extension continues the staircase pattern to (11.5, 5.5):
        dotted_start = boundary_points[-1]
        dotted_end = gp(11.5 - 1, 4.5)  # m=11.5, n=4.5
        dotted_exit = DashedLine(
            dotted_start, dotted_end,
            color='#f032e6', stroke_width=1.5, dash_length=0.06,
        )

        # Purple shaded background: to the RIGHT of the staircase (m >= 2n):
        poly_pts = list(boundary_points)
        # From last staircase point, go right to edge, then down, then back:
        last_bp = boundary_points[-1]
        poly_pts.append(np.array([gp(N_COLS + 0.3, 0)[0], last_bp[1], 0]))  # right at same height
        poly_pts.append(gp(N_COLS + 0.3, -0.3))  # bottom-right
        poly_pts.append(boundary_points[0])  # back to start

        purple_bg = Polygon(
            *poly_pts,
            fill_color='#f032e6', fill_opacity=0.08,
            stroke_width=0,
        )

        self.play(FadeIn(purple_bg), run_time=0.5)
        self.play(Create(purple_line), run_time=3, rate_func=linear)
        self.play(Create(dotted_exit), run_time=0.5)

        # Citation — positioned near the purple region, visually grouped:
        whitney34_cite = VGroup(
            Text("(b)", font_size=16, color='#f032e6'),
            Text("H. Whitney, 1934", font_size=14, color='#f032e6'),
            MathTex(r"f \text{ with no singular pts}", font_size=20, color='#f032e6'),
            MathTex(r"m \geq 2n", font_size=22, color='#f032e6'),
        ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        # Place it a smidge further right:
        whitney34_cite.next_to(gp(N_COLS + 0.5, 1), RIGHT, buff=0.8)

        # Curly brace connecting the purple region to the citation:
        brace_top = gp(N_COLS - 0.3, 4)
        brace_bot = gp(N_COLS - 0.3, 0)
        brace = BraceBetweenPoints(brace_top, brace_bot, direction=RIGHT,
                                    color='#f032e6', buff=0.05)
        brace.set_stroke(width=1.5)

        # Curved spline from brace tip to citation:
        brace_tip = brace.get_tip()
        cite_left = whitney34_cite.get_left()
        connector = CubicBezier(
            brace_tip,
            brace_tip + RIGHT * 0.5,
            cite_left + LEFT * 0.5,
            cite_left,
            color='#f032e6', stroke_width=1.5,
        )

        self.play(Create(brace), run_time=0.5)
        self.play(Create(connector), Write(whitney34_cite), run_time=1.5)
        self.wait(0.5)  # short delay before orange dots

        # ═══════════════════════════════════════════════════
        # Phase 4: Orange dots at m = 2n-1
        # → "H. Whitney 1944"
        # ═══════════════════════════════════════════════════

        # m = 2n-1 (just below the purple boundary):
        # n=1→m=1, n=2→m=3, n=3→m=5, n=4→m=7, n=5→m=9
        orange_dots = VGroup()
        orange_positions = []
        for n in range(N_ROWS):
            m_val = 2 * (n + 1) - 1  # m = 2n-1 (1-indexed)
            if 1 <= m_val <= N_COLS:
                pos = gp(m_val - 1, n)
                orange_positions.append(pos)
                dot = Dot(pos, radius=DOT_R * 2.5, color='#FF5C00', fill_opacity=0.9)
                orange_dots.add(dot)

        # Hollow orange circle at n=6, m=11 (off-grid, in the dashed margin):
        ghost_orange = Circle(radius=DOT_R * 2.5, color='#FF5C00', stroke_width=1.5)
        ghost_orange.move_to(gp(10, 5))  # m=11 (0-indexed=10), n=6 (0-indexed=5)
        ghost_orange.set_fill(opacity=0)

        self.play(Create(orange_dots), FadeIn(ghost_orange), run_time=1.5)

        # Citation — closer to right edge, bottom at ~n=8:
        whitney44_cite = VGroup(
            Text("(c)", font_size=16, color='#FF5C00'),
            Text("H. Whitney, 1944", font_size=14, color='#FF5C00'),
            MathTex(r"f \text{ with isolated singular pts}", font_size=20, color='#FF5C00'),
            MathTex(r"m = 2n - 1", font_size=22, color='#FF5C00'),
        ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        whitney44_cite.move_to(gp(N_COLS + 3, 8))  # further right of grid, bottom at ~n=8

        self.play(Write(whitney44_cite), run_time=1.5)
        self.wait(0.5)  # short delay before green circle

        # === Phase 5: Green circle at (n=2, m=2) → Whitney 1955 ===
        green_circle = Circle(radius=DOT_R * 4, color='#3cb44b', stroke_width=2.5)
        green_circle.move_to(gp(1, 1))  # (m=2, n=2) in 0-indexed
        green_circle.set_fill(opacity=0)

        self.play(Create(green_circle), run_time=0.8)

        whitney55_label = Text("[Whitney 1955]", font_size=16, color='#3cb44b')
        whitney55_label.to_edge(LEFT, buff=0.15)
        whitney55_label.shift(UP * 1.5)

        green_arrow = CubicBezier(
            green_circle.get_left(),
            green_circle.get_left() + LEFT * 0.5,
            whitney55_label.get_right() + RIGHT * 0.3,
            whitney55_label.get_right(),
            color='#3cb44b', stroke_width=1.5,
        )

        self.play(Create(green_arrow), Write(whitney55_label), run_time=1.5)
        self.wait(1)

        # === Phase 6: White circle at (n=14, m=2) — this project ===
        # n=14 → row index 13, m=2 → col index 1
        our_circle = Circle(radius=DOT_R * 4, color=WHITE, stroke_width=2.5)
        our_circle.move_to(gp(1, 13))  # (m=2, n=14) in 0-indexed
        our_circle.set_fill(opacity=0)

        asterisk = Text("*", font_size=20, color=WHITE, weight=BOLD)
        asterisk.move_to(gp(1.5, 13.5))  # slightly up-right of the circle

        self.play(Create(our_circle), Write(asterisk), run_time=1)

        footnote = Text("(* this project)", font_size=14, color=GREY_B)
        footnote.to_edge(DOWN, buff=0.2)
        self.play(Write(footnote), run_time=0.8)

        self.wait(5)  # extra hold — let the reader catch up after the rush
