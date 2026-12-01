"""
Segment: Mammoth 3D point cloud → blue frustum → UMAP embedding.

ThreeDScene with ~500 Dot3D in region colors, static (no spin).
Frustum appears, causal beat, then 2D embedding materializes.
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import manim_merkle_hash
manim_merkle_hash.install()

from manim import *
import numpy as np
import json


PART_COLORS = [
    '#e6194B', '#3cb44b', '#f58231', '#4363d8', '#911eb4',
    '#17becf', '#f032e6', '#8fce00', '#e6194B', '#17becf', '#17becf',
]


class MammothFrustum(ThreeDScene):
    """3D mammoth point cloud → frustum → UMAP embedding."""

    def construct(self):
        MAMMOTH = '/home/heath/Ruach-Tov/research/Modulation/datasets/mammoth'

        # Load mammoth data:
        with open(f'{MAMMOTH}/mammoth_umap.json') as f:
            mdata = json.load(f)
        X3d = np.array(mdata['3d'])
        labels = np.array(mdata['labels'])

        self.set_camera_orientation(phi=70 * DEGREES, theta=-45 * DEGREES)

        # Subsample for performance:
        np.random.seed(8)
        N_SHOW = 2000
        indices = np.random.choice(len(X3d), N_SHOW, replace=False)

        # Normalize to fit left side of screen:
        pts = X3d[indices].copy()
        pts -= pts.mean(axis=0)
        pts /= np.abs(pts).max() * 0.8

        # Build 3D point cloud (shifted left):
        mammoth_dots = VGroup()
        for i, idx in enumerate(indices):
            x, y, z = pts[i]
            dot = Dot3D(
                point=np.array([x - 2.5, y, z]),
                radius=0.018,
                color=PART_COLORS[labels[idx]],
            )
            dot.set_opacity(0.7)
            mammoth_dots.add(dot)

        # Title:
        title = Text("A spring-model data splatterer", font_size=28, color='#FF5C00')
        self.add_fixed_in_frame_mobjects(title)
        title.to_edge(UP, buff=0.3)

        self.play(Write(title), run_time=1)
        self.play(Create(mammoth_dots), run_time=2)
        self.wait(6)  # static hold — voice-over describes the mammoth

        # Frustum (fixed in frame — screen space):
        src_s = np.array([-1.0, -0.3, 0])
        dst_s = np.array([2.5, -0.3, 0])
        u = np.array([1, 0, 0])
        n = np.array([0, 1, 0])
        a0, a1 = 0.5, 1.4
        p_src = src_s + u * 0.3
        p_dst = dst_s - u * 0.3

        frustum = VGroup(*[
            Polygon(
                p_src + n * a0 * k, p_src - n * a0 * k,
                p_dst - n * a1 * k, p_dst + n * a1 * k,
                fill_color='#00b7ff', fill_opacity=0.16,
                stroke_color='#40cfff', stroke_width=1.2, stroke_opacity=0.5,
            ) for k in (1.0, 0.72, 0.45)
        ])
        self.add_fixed_in_frame_mobjects(frustum)

        # Seed=8 UMAP embedding (render a simple version with colored dots):
        # Load cached embeddings:
        import pickle
        with open('/tmp/mammoth_embeddings.pkl', 'rb') as f:
            embeddings = pickle.load(f)
        X_2d = embeddings[8]

        # Canonical alignment:
        c_green = X_2d[labels == 1].mean(axis=0)
        c_orange = X_2d[labels == 2].mean(axis=0)
        go_vec = c_orange - c_green
        angle = np.arctan2(go_vec[1], go_vec[0])
        rot = np.pi - angle
        R_mat = np.array([[np.cos(rot), -np.sin(rot)], [np.sin(rot), np.cos(rot)]])
        center = (c_green + c_orange) / 2
        X_2d_aligned = (X_2d - center) @ R_mat.T
        c9 = (X_2d[labels == 9].mean(axis=0) - center) @ R_mat.T
        if c9[1] > 0:
            X_2d_aligned[:, 1] *= -1

        # Normalize to fit right side:
        X_2d_aligned -= X_2d_aligned.mean(axis=0)
        X_2d_aligned /= np.abs(X_2d_aligned).max() * 0.6

        # Build 2D embedding dots (subsample, fixed in frame):
        emb_dots = VGroup()
        emb_indices = np.random.choice(len(X_2d_aligned), N_SHOW, replace=False)
        for idx in emb_indices:
            x, y = X_2d_aligned[idx]
            dot = Dot(
                point=np.array([x + 3.5, y - 0.3, 0]),
                radius=0.012,
                color=PART_COLORS[labels[idx]],
            )
            dot.set_opacity(0.5)
            emb_dots.add(dot)
        self.add_fixed_in_frame_mobjects(emb_dots)
        emb_dots.set_opacity(0)

        # Choreography:
        frustum.save_state()
        frustum.set_opacity(0)
        self.play(Restore(frustum), run_time=0.8)
        self.wait(1.0)  # causal beat

        self.play(emb_dots.animate.set_opacity(0.5), run_time=2.0)
        self.play(FadeOut(frustum), run_time=0.6)

        # Dataset reference:
        ref = Text("PAIR-code/understanding-umap mammoth (10K pts, 11 regions)",
                   font_size=12, color=GREY_D)
        self.add_fixed_in_frame_mobjects(ref)
        ref.to_edge(DOWN, buff=0.2)
        self.play(FadeIn(ref), run_time=0.5)

        self.wait(6)
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1.5)
