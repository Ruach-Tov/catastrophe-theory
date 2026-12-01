"""
Segment: FSK/FM seed=42 embedding with keyfob dots streaming in.

Shows the clean 8-class UMAP embedding, then keyfob samples
appear one by one, forming the arc from FM to FSK clusters —
revealing that UMAP can't be used as an embedding space.

Entry: blank (black)
Exit: embedding with keyfob arc visible
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from manim import *
import numpy as np
import json


CLASS_COLORS = {
    '2-FSK': '#e6194B', '4-FSK': '#f58231', 'MSK': '#ffe119', 'GFSK': '#bfef45',
    'NBFM (synth)': '#3cb44b', 'WBFM (synth)': '#42d4f4',
    'NBFM (real OTA)': '#4363d8', 'WBFM (real OTA)': '#911eb4',
}


class KeyfobProjection(Scene):
    """Seed=42 FSK/FM embedding → keyfob dots stream in."""

    def construct(self):
        DATA = '/home/heath/Ruach-Tov/research/Modulation/datasets'
        
        # Load coordinates:
        with open(f'{DATA}/keyfob_umap_coords.json') as f:
            coords = json.load(f)
        
        base_X = np.array(coords['base_X_2d'])
        base_labels = coords['base_labels']
        keyfob_X = np.array(coords['keyfob_umap'])
        
        # Map UMAP coordinates to manim screen coordinates:
        # Center and scale to fit [-6, 6] x [-4, 4]:
        all_pts = np.vstack([base_X, keyfob_X])
        cx, cy = all_pts[:, 0].mean(), all_pts[:, 1].mean()
        scale = 5.0 / max(all_pts[:, 0].max() - all_pts[:, 0].min(),
                           all_pts[:, 1].max() - all_pts[:, 1].min())
        
        def to_screen(x, y):
            return np.array([(x - cx) * scale, (y - cy) * scale, 0])
        
        # === Phase 1: Show the 8-class embedding ===
        base_dots = VGroup()
        for i, (x, y) in enumerate(base_X):
            label = base_labels[i]
            color = CLASS_COLORS.get(label, WHITE)
            dot = Dot(to_screen(x, y), radius=0.03, color=color)
            dot.set_opacity(0.6)
            base_dots.add(dot)
        
        # Legend:
        legend = VGroup()
        for cls, color in CLASS_COLORS.items():
            dot = Dot(ORIGIN, radius=0.06, color=color)
            text = Text(cls, font_size=10, color=color)
            row = VGroup(dot, text).arrange(RIGHT, buff=0.1)
            legend.add(row)
        legend.arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        legend.to_corner(UL, buff=0.3)
        legend.set_opacity(0.8)
        
        self.play(Create(base_dots), run_time=2)
        self.play(FadeIn(legend), run_time=0.5)
        self.wait(3)  # voice-over: "these points are from the Mendeley dataset..."
        
        # === Phase 2: Stream keyfob dots ===
        # Subsample for animation (show ~100 dots streaming, not all 2438):
        n_keyfob = len(keyfob_X)
        n_show = min(150, n_keyfob)
        step = max(1, n_keyfob // n_show)
        keyfob_indices = list(range(0, n_keyfob, step))[:n_show]
        
        # Keyfob legend entry:
        kf_dot = Dot(ORIGIN, radius=0.06, color='#FFD700')
        kf_text = Text("Keyfob (unseen)", font_size=10, color='#FFD700')
        kf_legend = VGroup(kf_dot, kf_text).arrange(RIGHT, buff=0.1)
        kf_legend.next_to(legend, DOWN, buff=0.15, aligned_edge=LEFT)
        
        self.play(FadeIn(kf_legend), run_time=0.5)
        
        # Stream dots in batches:
        keyfob_dots = VGroup()
        batch_size = 10
        for batch_start in range(0, len(keyfob_indices), batch_size):
            batch = keyfob_indices[batch_start:batch_start + batch_size]
            new_dots = VGroup()
            for idx in batch:
                x, y = keyfob_X[idx]
                dot = Dot(to_screen(x, y), radius=0.04, color='#FFD700')
                dot.set_opacity(0.9)
                new_dots.add(dot)
                keyfob_dots.add(dot)
            
            self.play(FadeIn(new_dots), run_time=0.15)
        
        self.wait(2)  # the arc is visible
        
        # === Phase 3: Annotation ===
        note = Text(
            "The keyfob samples arc across\n"
            "the 'empty' space between clusters.\n"
            "UMAP cannot be used as an embedding space.",
            font_size=16, color=YELLOW,
        )
        note.to_edge(DOWN, buff=0.3)
        self.play(Write(note), run_time=1.5)
        self.wait(4)  # voice-over: "what happened? can it be fixed?"
        
        self.play(FadeOut(note), run_time=0.5)
        self.wait(1)
        
        # Exit: everything visible, ready for fade-to-black at concat time
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)
