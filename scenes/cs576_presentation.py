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
        # SECTION 2: Keyfob Waterfall — actual SDR capture
        # ═══════════════════════════════════════════════════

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

        # ═══════════════════════════════════════════════════
        # SECTION 3: FSK/FM UMAP — seed stability then keyfob
        # ═══════════════════════════════════════════════════

        PLOTS = '/home/heath/Ruach-Tov/research/Modulation/datasets'
        
        # Show the 10-seed stability panel:
        umap_seeds_img = ImageMobject(f'{PLOTS}/fsk_fm_10seeds_5x2.png')
        umap_seeds_img.scale_to_fit_height(6.5)  # 5×2 panel is wide (AR=2.5)
        
        self.play(FadeIn(umap_seeds_img), run_time=1.5)
        self.wait(6)  # voice-over about UMAP stability across seeds

        self.play(FadeOut(umap_seeds_img), run_time=1)
        
        # === 0:42 — Keyfob projection (inline from keyfob_projection.py logic) ===
        
        import json as _json
        with open(f'{PLOTS}/keyfob_umap_coords.json') as _f:
            _coords = _json.load(_f)
        
        base_X = np.array(_coords['base_X_2d'])
        base_labels = _coords['base_labels']
        keyfob_X = np.array(_coords['keyfob_umap'])
        
        # Map to screen coords:
        all_pts = np.vstack([base_X, keyfob_X])
        cx, cy = all_pts[:, 0].mean(), all_pts[:, 1].mean()
        scale = 5.0 / max(all_pts[:, 0].max() - all_pts[:, 0].min(),
                           all_pts[:, 1].max() - all_pts[:, 1].min())
        
        def to_screen(x, y):
            return np.array([(x - cx) * scale, (y - cy) * scale, 0])
        
        CLASS_COLORS = {
            '2-FSK': '#e6194B', '4-FSK': '#f58231', 'MSK': '#ffe119', 'GFSK': '#bfef45',
            'NBFM (synth)': '#3cb44b', 'WBFM (synth)': '#42d4f4',
            'NBFM (real OTA)': '#4363d8', 'WBFM (real OTA)': '#911eb4',
        }
        
        base_dots = VGroup()
        for i, (x, y) in enumerate(base_X):
            label = base_labels[i]
            color = CLASS_COLORS.get(label, WHITE)
            dot = Dot(to_screen(x, y), radius=0.03, color=color)
            dot.set_opacity(0.6)
            base_dots.add(dot)
        
        legend = VGroup()
        for cls, color in CLASS_COLORS.items():
            d = Dot(ORIGIN, radius=0.06, color=color)
            t = Text(cls, font_size=10, color=color)
            legend.add(VGroup(d, t).arrange(RIGHT, buff=0.1))
        legend.arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        legend.to_corner(UL, buff=0.3).set_opacity(0.8)
        
        self.play(Create(base_dots), run_time=2)
        self.play(FadeIn(legend), run_time=0.5)
        self.wait(3)
        
        # Desaturate:
        grey_dots = VGroup()
        for dot in base_dots:
            gd = dot.copy(); gd.set_color(GREY_D); gd.set_opacity(0.3)
            grey_dots.add(gd)
        self.play(Transform(base_dots, grey_dots), FadeOut(legend), run_time=1.5)
        self.wait(1)
        
        # Show the API call:
        code_text = Code(
            code_string="kf_umap = umap.UMAP.transform(keyfob_scaled)",
            language="python", background="window", formatter_style="monokai",
        )
        code_text.to_edge(UP, buff=0.3).scale(0.8)
        self.play(FadeIn(code_text), run_time=1)
        self.wait(1)
        
        # Stream keyfob dots:
        n_keyfob = len(keyfob_X)
        step = max(1, n_keyfob // 150)
        keyfob_indices = list(range(0, n_keyfob, step))[:150]
        
        kf_legend = VGroup(
            Dot(ORIGIN, radius=0.06, color='#FF5C00'),
            Text("Keyfob (unseen)", font_size=10, color='#FF5C00')
        ).arrange(RIGHT, buff=0.1)
        kf_legend.next_to(code_text, DOWN, buff=0.3, aligned_edge=LEFT)
        self.play(FadeIn(kf_legend), run_time=0.5)
        
        for batch_start in range(0, len(keyfob_indices), 10):
            batch = keyfob_indices[batch_start:batch_start + 10]
            new_dots = VGroup(*[
                Dot(to_screen(*keyfob_X[idx]), radius=0.04, color='#FF5C00').set_opacity(0.9)
                for idx in batch
            ])
            self.play(FadeIn(new_dots), run_time=0.15)
        
        self.wait(5)
        self.play(FadeOut(code_text), FadeOut(kf_legend), run_time=0.5)
        self.wait(1)
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)
        
        # === Transition to 4-way comparison ===
        keyfob_4way_img = ImageMobject(f'{PLOTS}/farmstead_fsk_fm_keyfob_4way.png')
        keyfob_4way_img.scale_to_fit_height(6.5)  # fit height (4:1 aspect too wide for width)
        self.play(FadeIn(keyfob_4way_img), run_time=1.5)
        self.wait(8)  # hold for viewer to absorb similarity across all 4 methods
        self.play(FadeOut(keyfob_4way_img), run_time=1)

        # === Transition to J_Δ 6-panel ===
        jac_img = ImageMobject(f'{PLOTS}/fsk_fm_jacobian_6panel.png')
        jac_img.scale_to_fit_width(13)
        self.play(FadeIn(jac_img), run_time=1.5)
        self.wait(8)  # voice-over: "spoiler... we develop J_Δ..."
        self.play(FadeOut(jac_img), run_time=1)

        # ═══════════════════════════════════════════════════
        # SECTION 4: Cube vs Open Box — the key result
        # ═══════════════════════════════════════════════════

        SNOCONE = f'{PLOTS}/snocone'

        cube_box_img = ImageMobject(f'{SNOCONE}/cube_vs_openbox_directions.png')
        cube_box_img.scale_to_fit_width(13)
        
        self.play(FadeIn(cube_box_img), run_time=1.5)

        caption2 = Text("Smooth mappings have smooth heatmaps of principal components.\n"
                        "The heatmap derives from our approximate discrete Jacobian J_Δ.",
                        font_size=16, color=YELLOW)
        caption2.to_edge(DOWN, buff=0.2)
        self.play(Write(caption2))
        
        self.wait(10)  # voice-over about key result

        # Transition to entropy histograms:
        self.play(FadeOut(caption2), run_time=0.5)
        
        entropy_img = ImageMobject(f'{SNOCONE}/cube_vs_openbox_entropy_histograms.png')
        entropy_img.scale_to_fit_width(13)
        
        self.play(FadeOut(cube_box_img), FadeIn(entropy_img), run_time=1.5)
        self.wait(8)  # voice-over about entropy separation

        self.play(FadeOut(entropy_img), run_time=1)
        
        # Presentation continues from here — more sections TBD
        self.wait(2)
