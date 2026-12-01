"""
ruach_manim — local extensions to manim for Ruach Tov research animations.

Idioms:
  - Attribution: every scene carries provenance (who, when, what paper)
  - Hash verification: animated objects can display their construction hash
  - Arnol'd conventions: standard colors for folds (red), cusps (red), 
    surfaces (blue-purple gradient), projection planes (grey), 
    tracing points (yellow), horizon/max curves (red)
  - Paired comparison: side-by-side scenes with matched parameters
  - Neural network overlays: show activation regions, silenced neurons,
    fold singularities in the decision boundary

Usage:
    from ruach_manim import RuachScene, ArnoldColors, attribution

    class MyScene(RuachScene):
        ATTRIBUTION = attribution(
            authors=["Heath Hunnicutt", "Mavchin"],
            reference="Arnol'd, Catastrophe Theory, Ch. 10",
            date="2026-11-26",
        )
        
        def construct(self):
            self.show_attribution()
            # ... your scene ...
"""

from manim import *
import numpy as np
import math
from dataclasses import dataclass
from typing import List, Optional
from collections import Counter


# ─── Reading Time from Information Content ───────────────

# Approximate English word frequencies (top ~200 words cover ~60% of text).
# From Zipf's law: freq(rank r) ≈ 0.1 / r
# We use a small built-in table for common words; unknown words get a
# default frequency that gives them HIGH information content.

_COMMON_WORDS = {
    'the': 0.07, 'of': 0.036, 'and': 0.028, 'a': 0.026, 'to': 0.026,
    'in': 0.023, 'is': 0.017, 'it': 0.011, 'that': 0.011, 'was': 0.010,
    'for': 0.009, 'on': 0.009, 'are': 0.008, 'with': 0.007, 'as': 0.007,
    'at': 0.006, 'be': 0.006, 'this': 0.006, 'from': 0.005, 'or': 0.005,
    'an': 0.005, 'by': 0.004, 'not': 0.004, 'but': 0.004, 'its': 0.003,
    'all': 0.003, 'can': 0.003, 'has': 0.003, 'one': 0.003, 'each': 0.002,
    'which': 0.002, 'their': 0.002, 'if': 0.002, 'will': 0.002, 'do': 0.002,
    'when': 0.002, 'no': 0.002, 'we': 0.002, 'more': 0.002, 'two': 0.001,
    'where': 0.001, 'into': 0.001, 'then': 0.001, 'same': 0.001,
}
_DEFAULT_FREQ = 0.00005  # rare word — high information


def token_entropy(word: str) -> float:
    """H(token) = -log2(P(token)). Higher for rare/surprising words."""
    w = word.lower().strip('.,;:!?()[]"\'—–-')
    if not w:
        return 0.0
    freq = _COMMON_WORDS.get(w, _DEFAULT_FREQ)
    return -math.log2(freq)


# Global pace multiplier. 1.0 = default reading speed.
# < 1.0 = faster presentation (expert audience).
# > 1.0 = slower (new audience, complex material).
# Set once at the top of a scene or in a config file.
PACE = 1.0

# --- House color spectra (single source of truth) ---
# Used in matplotlib heatmaps and manim visualizations.
# Each is a list of (position, hex_color) stops for LinearSegmentedColormap.
# The snap discontinuity at 0.139/0.140 makes the boundary between
# "colored" and "grey" visually crisp.

# Teal | grey | rose -- for injectivity / gap-ratio heatmaps:
TEAL_GREY_ROSE_SPECTRUM = [
    (0.000, '#009988'),
    (0.139, '#009988'),
    (0.140, '#999999'),
    (0.404, '#999999'),
    (0.470, '#CC6688'),
    (0.735, '#CC6688'),
    (1.000, '#EE3377'),
]

# Blue | grey | orange -- for entropy heatmaps (colorblind-safe pair):
BLUE_GREY_ORANGE_SPECTRUM = [
    (0.000, '#00A1FF'),
    (0.139, '#00A1FF'),
    (0.140, '#999999'),
    (0.404, '#999999'),
    (0.470, '#CC8855'),
    (0.735, '#CC8855'),
    (1.000, '#FF5C00'),
]

# Active entropy spectrum (switch by reassigning):
ENTROPY_SPECTRUM = BLUE_GREY_ORANGE_SPECTRUM


def set_pace(pace: float):
    """Set the global presentation pace. 1.0 = normal, 0.5 = double speed, 2.0 = half speed."""
    global PACE
    PACE = pace


def reading_time(text: str, seconds_per_bit: float = 0.15,
                 min_seconds: float = 1.5, max_seconds: float = 12.0) -> float:
    """Calculate display time for text based on Σ H(token_i) × PACE.
    
    The duration is proportional to the INFORMATION CONTENT of the text,
    not its word count. Common words (the, is, a) contribute ~3.8 bits each.
    Rare words (singularity, coalesce) contribute ~14+ bits each.
    
    seconds_per_bit: base rate — how long each bit needs on screen.
      ~0.15s/bit ≈ comfortable reading pace for presented text.
    
    PACE: global multiplier. Applied after the per-utterance calculation.
    
    Returns seconds, clamped to [min_seconds, max_seconds] AFTER pace scaling.
    """
    words = text.split()
    if not words:
        return min_seconds
    total_H = sum(token_entropy(w) for w in words)
    duration = total_H * seconds_per_bit * PACE
    return max(min_seconds, min(max_seconds, duration))


# ─── Standard Colors (Arnol'd conventions) ───────────────

class ArnoldColors:
    """Color conventions for catastrophe theory animations."""
    FOLD = RED                    # fold lines, cusp curves
    CUSP = RED                    # cusp points
    SURFACE = [BLUE_B, PURPLE_B]  # surface gradient
    TERRAIN = [GREEN_D, GREEN_E]  # landscape surfaces
    PLANE = GREY                  # projection planes
    TRACE = YELLOW                # moving points, surveyor rays
    TRACE_LIGHT = YELLOW_A        # secondary traces
    HORIZON = RED                 # max function curves
    SINGULARITY = YELLOW          # singular points (dots)
    # Neural network extensions:
    ACTIVE = GREEN                # active neurons / regions
    SILENCED = RED_D              # dead/silenced neurons
    GATE = GOLD                   # one-way gate action
    RELU_POS = BLUE               # ReLU positive region
    RELU_NEG = GREY_D             # ReLU negative region (zero output)


# ─── Attribution ──────────────────────────────────────────

@dataclass
class Attribution:
    authors: List[str]
    reference: str
    date: str
    collective: str = "Ruach Tov Collective"
    note: Optional[str] = None


def attribution(**kwargs) -> Attribution:
    return Attribution(**kwargs)


# ─── Base Scene ───────────────────────────────────────────

class RuachScene(ThreeDScene):
    """Base scene with attribution, standard setup, and utilities."""
    
    ATTRIBUTION: Optional[Attribution] = None

    def show_attribution(self, duration=None):
        """Display attribution card at the start of the scene.
        Duration auto-calculated from information content if not specified."""
        if self.ATTRIBUTION is None:
            return
        a = self.ATTRIBUTION
        
        lines = [
            Text(a.reference, font_size=24),
            Text(f"by {', '.join(a.authors)}", font_size=18),
            Text(f"{a.collective}, {a.date}", font_size=14, color=GREY),
        ]
        if a.note:
            lines.append(Text(a.note, font_size=14, color=GREY))
        
        # Auto-calculate reading time from information content:
        if duration is None:
            full_text = ' '.join([a.reference] + a.authors + [a.collective, a.date])
            if a.note:
                full_text += ' ' + a.note
            duration = reading_time(full_text)
        
        group = VGroup(*lines).arrange(DOWN, buff=0.2)
        self.add_fixed_in_frame_mobjects(*lines)
        self.play(*[Write(l) for l in lines])
        self.wait(duration)
        self.play(*[FadeOut(l) for l in lines])

    def annotate(self, text, corner=DL, font_size=14, color=WHITE, hold=True):
        """Add a corner annotation (the Arnol'd commentary style).
        If hold=True, waits for reading_time(text) before returning."""
        note = Text(text, font_size=font_size, color=color)
        self.add_fixed_in_frame_mobjects(note)
        note.to_corner(corner)
        self.play(Write(note))
        if hold:
            self.wait(reading_time(text))
        return note

    def dismiss(self, *mobjects):
        """Fade out annotations."""
        self.play(*[FadeOut(m) for m in mobjects])


class RuachScene2D(Scene):
    """Base 2D scene with the same utilities."""
    
    ATTRIBUTION: Optional[Attribution] = None

    def show_attribution(self, duration=2):
        if self.ATTRIBUTION is None:
            return
        a = self.ATTRIBUTION
        lines = [
            Text(a.reference, font_size=24),
            Text(f"by {', '.join(a.authors)}", font_size=18),
            Text(f"{a.collective}, {a.date}", font_size=14, color=GREY),
        ]
        group = VGroup(*lines).arrange(DOWN, buff=0.2)
        self.play(*[Write(l) for l in lines])
        self.wait(duration)
        self.play(*[FadeOut(l) for l in lines])

    def annotate(self, text, corner=DL, font_size=14, color=WHITE):
        note = Text(text, font_size=font_size, color=color)
        note.to_corner(corner)
        self.play(Write(note))
        return note

    def dismiss(self, *mobjects):
        self.play(*[FadeOut(m) for m in mobjects])


# ─── Reusable Components ─────────────────────────────────

def make_projection_plane(x_range=(-2, 2), y_range=(-2, 2), z=0):
    """A standard translucent projection plane."""
    return Surface(
        lambda u, v: np.array([u, v, z]),
        u_range=x_range,
        v_range=y_range,
        resolution=(10, 10),
        fill_opacity=0.08,
        stroke_width=0.2,
        stroke_color=ArnoldColors.PLANE,
    )


def make_fold_surface(u_range=(-1.5, 1.5), v_range=(-1.5, 1.5)):
    """Whitney's fold: (x₁, x₂) → (x₁², x₂, x₁)."""
    surface = Surface(
        lambda u, v: np.array([u**2, v, u]),
        u_range=u_range,
        v_range=v_range,
        resolution=(30, 30),
        fill_opacity=0.6,
    )
    surface.set_color_by_gradient(*ArnoldColors.SURFACE)
    return surface


def make_cusp_surface(u_range=(-1.3, 1.3), v_range=(-2.5, 1.0)):
    """Whitney's cusp: (x₁, x₂) → (x₁³ + x₁x₂, x₂, x₁)."""
    surface = Surface(
        lambda u, v: np.array([u**3 + u * v, v, u]),
        u_range=u_range,
        v_range=v_range,
        resolution=(40, 30),
        fill_opacity=0.4,
        stroke_width=0.3,
    )
    surface.set_color_by_gradient(*ArnoldColors.SURFACE)
    return surface


def make_cusp_curve(t_range=(-0.9, 0.9)):
    """The cusp curve (semi-cubic parabola) on the projection plane."""
    return ParametricFunction(
        lambda t: np.array([-2 * t**3, -3 * t**2, 0]),
        t_range=t_range,
        color=ArnoldColors.CUSP,
        stroke_width=3,
    )


def make_relu_plot(axes, x_range=(-3, 3)):
    """ReLU = max(0, x) on given axes."""
    return axes.plot(
        lambda x: max(0, x),
        x_range=x_range,
        color=ArnoldColors.HORIZON,
        stroke_width=4,
    )


# ─── Neural Network Visualization ────────────────────────

def make_activation_boundary(weight, bias, x_range=(-3, 3), y_range=(-3, 3)):
    """The fold line z = w·x + b = 0 for a single neuron.
    Returns a Line on the (x₁, x₂) plane."""
    # w₁x₁ + w₂x₂ + b = 0
    if len(weight) == 2:
        w1, w2 = weight
        if abs(w2) > 1e-8:
            # x₂ = -(w₁x₁ + b) / w₂
            start = np.array([x_range[0], -(w1 * x_range[0] + bias) / w2, 0])
            end = np.array([x_range[1], -(w1 * x_range[1] + bias) / w2, 0])
        else:
            x_cross = -bias / w1 if abs(w1) > 1e-8 else 0
            start = np.array([x_cross, y_range[0], 0])
            end = np.array([x_cross, y_range[1], 0])
        return Line(start, end, color=ArnoldColors.FOLD, stroke_width=2)
    return None


def code_block(lines, font_size=16, pitch=None, blank_pitch=0.6, x_left=0.0, y_top=0.0):
    """Fixed-pitch code layout — the typesetting fix for arrange(DOWN) wobble.

    manim Text bounding boxes vary with glyph content (an 'x'-only line is
    h=0.12, a line with parens/descenders h=0.22 at font_size=16), so
    VGroup.arrange(DOWN, buff=...) produces wobbly baselines and crowding;
    empty Text('') has ZERO height so spacers do nothing. This helper places
    each line at a FIXED pitch like a terminal: line i sits at
    y_top - (cumulative pitch), LEFT edges aligned at x_left.

    lines: list of (text, kwargs_dict) or plain strings or None for a blank
           line (consumes blank_pitch * pitch of vertical space, no mobject).
    pitch: baseline-to-baseline distance; default 1.9 * height of a reference
           glyph line at font_size (ascender+descender+comfortable lead).
    Returns VGroup of only the REAL lines (safe to iterate for reveals).
    """
    from manim import Text, VGroup, LEFT
    import numpy as np
    ref = Text("Apgjy|()", font_size=font_size, font="Monospace")
    if pitch is None:
        pitch = ref.height * 1.9
    group = VGroup()
    y = y_top
    for item in lines:
        if item is None:
            y -= pitch * blank_pitch
            continue
        if isinstance(item, str):
            text, kw = item, {}
        else:
            text, kw = item
        kw.setdefault('font', 'Monospace')
        kw.setdefault('font_size', font_size)
        # manim Text drops leading whitespace — convert indentation to an
        # x-offset (measured in reference 'M' advance widths):
        stripped = text.lstrip(' ')
        n_indent = len(text) - len(stripped)
        char_w = Text('MM', font=kw['font'], font_size=kw['font_size']).width / 2
        t = Text(stripped if stripped else ' ', **kw)
        indent_dx = n_indent * char_w
        # place by LEFT edge and CAP line: top of line box at current y
        t.move_to(np.array([x_left + indent_dx, y, 0]), aligned_edge=LEFT)
        t.shift((y - t.get_top()[1]) * np.array([0., 1., 0.]) * 0)  # left-aligned; vertical via next line
        top = t.get_top()[1]
        t.shift(np.array([0., y - top, 0.]))
        group.add(t)
        y -= pitch
    return group


def text_stack(lines, x_left=0.0, y_top=0.0, lead=1.45, gap_scale=0.55):
    """Mixed-size text block with per-line proportional pitch.

    code_block uses FIXED pitch (right for code, one font size). For
    citation/title blocks with mixed font sizes, each line's vertical
    space should scale with ITS OWN size. Here each line advances
      pitch_i = lead * cap_height(font_size_i)
    where cap_height is measured from a reference glyph string at that
    size (bounding boxes vary per content; the reference normalizes).
    None = extra gap of gap_scale * last pitch.

    lines: list of (text, kwargs) or plain strings or None.
    Returns VGroup of real lines, top-left anchored at (x_left, y_top).
    """
    from manim import Text, VGroup, LEFT
    import numpy as np
    group = VGroup()
    y = y_top
    last_pitch = 0.5
    ref_cache = {}
    for item in lines:
        if item is None:
            y -= gap_scale * last_pitch
            continue
        text, kw = (item, {}) if isinstance(item, str) else item
        fs = kw.get('font_size', 16)
        if fs not in ref_cache:
            ref_cache[fs] = Text("ApgyQ|", font_size=fs).height
        t = Text(text, **kw)
        t.move_to(np.array([x_left, y, 0]), aligned_edge=LEFT)
        t.shift(np.array([0., y - t.get_top()[1], 0.]))
        group.add(t)
        last_pitch = lead * ref_cache[fs]
        y -= last_pitch
    return group
