"""Première animation de continuité — Manim Community 0.19.0.

Rendu depuis la racine du dépôt :
    python -m manim -qh --fps 30 sources/continuite.py ImageDifferente

5 secondes, dont 2,8 secondes d'approche. Repère orthonormé.
Le petit espace entre les crochets est une convention graphique d'exclusion,
pas un intervalle retiré du domaine : seul x = 0 est exclu de la parabole.
"""

from manim import *
import numpy as np


BG = "#101827"
INK = "#F4F7FC"
MUTED = "#A9B6CA"
GRID = "#35445C"
CURVE = "#CBD5E1"
LEFT_COLOR = "#56D5F5"
RIGHT_COLOR = "#A9E078"
IMAGE_COLOR = "#FFBF69"
ALERT = "#FF8F98"
FONT = "DejaVu Sans"


class ImageDifferente(Scene):
    """Les limites latérales valent 0, tandis que f(0) = 2."""

    def construct(self):
        self.camera.background_color = BG

        def text(value, size=26, color=INK):
            return Text(value, font=FONT, font_size=size, color=color)

        def math(value, size=34, color=INK):
            return MathTex(value, font_size=size, color=color)

        title = text("Continuité en a = 0", 39).to_edge(UP, buff=0.32)
        subtitle = text("Deux limites égales… mais une image différente", 22, MUTED)
        subtitle.next_to(title, DOWN, buff=0.15)

        # Même unité graphique en abscisse et en ordonnée : 1 unité = 1 scène.
        plane = NumberPlane(
            x_range=[-2.5, 2.5, 0.5], y_range=[-0.5, 4.5, 0.5],
            x_length=5, y_length=5,
            background_line_style={"stroke_color": GRID, "stroke_width": 1,
                                   "stroke_opacity": 0.65},
            axis_config={"stroke_color": MUTED, "stroke_width": 2.2,
                         "include_tip": True, "tip_width": 0.12,
                         "tip_height": 0.12, "include_ticks": False},
        ).move_to([-3.45, -0.22, 0])
        axes = VGroup()
        for val in [-2, -1, 1, 2]:
            axes.add(math(str(val), 21, MUTED).next_to(plane.c2p(val, 0), DOWN, buff=0.13))
        for val in [1, 2, 3, 4]:
            axes.add(math(str(val), 21, MUTED).next_to(plane.c2p(0, val), LEFT, buff=0.15))
        axes.add(math("0", 21, MUTED).move_to(plane.c2p(-0.2, -0.25)))
        axes.add(math("x", 26).next_to(plane.c2p(2.5, 0), RIGHT, buff=0.1))
        axes.add(math("y", 26).next_to(plane.c2p(0, 4.5), UP, buff=0.1))

        curve_left = plane.plot(lambda x: x*x, x_range=[-2, -0.10, 0.015],
                                color=CURVE, stroke_width=4)
        curve_right = plane.plot(lambda x: x*x, x_range=[0.10, 2, 0.015],
                                 color=CURVE, stroke_width=4)
        endpoints = VGroup(*(Dot(plane.c2p(x, 4), radius=0.05, color=CURVE)
                             for x in [-2, 2]))

        def open_bracket(x, direction):
            # Pieds tournés vers le point exclu, à l'extérieur de la branche.
            center = plane.c2p(x, 0)
            points = [center + np.array([direction*0.075, 0.12, 0]),
                      center + np.array([0, 0.12, 0]),
                      center + np.array([0, -0.12, 0]),
                      center + np.array([direction*0.075, -0.12, 0])]
            return VMobject(color=INK, stroke_width=3.3).set_points_as_corners(points)

        brackets = VGroup(open_bracket(-0.10, 1), open_bracket(0.10, -1)).set_z_index(7)
        fixed_dot = Dot(plane.c2p(0, 2), radius=0.085, color=IMAGE_COLOR).set_z_index(9)
        fixed_label = math("f(0)=2", 30, IMAGE_COLOR)
        fixed_label.next_to(fixed_dot, RIGHT, buff=0.22).shift(UP*0.45)
        excluded_label = text("(0 ; 0) exclu", 19, MUTED)
        excluded_label.move_to(plane.c2p(-1.25, -0.8))

        divider = Line([0, -2.95, 0], [0, 2.35, 0], color=GRID, stroke_width=1.5)
        domain = math(r"x\in[-2\,;2]", 25, MUTED).move_to([3.35, 2.22, 0])
        definition = math(r"f(x)=\begin{cases}x^2&\text{si }x\ne0,\\[3pt]2&\text{si }x=0.\end{cases}", 34)
        definition.move_to([3.35, 1.35, 0])

        left_caption = text("À gauche de 0", 22, LEFT_COLOR).move_to([1.98, 0.23, 0])
        right_caption = text("À droite de 0", 22, RIGHT_COLOR).move_to([4.75, 0.23, 0])
        left_limit = math(r"\lim_{x\to 0^-}f(x)=0", 30, LEFT_COLOR).move_to([1.98, -0.42, 0])
        right_limit = math(r"\lim_{x\to 0^+}f(x)=0", 30, RIGHT_COLOR).move_to([4.75, -0.42, 0])

        tracker = ValueTracker(1.72)
        left_dot = always_redraw(lambda: Dot(plane.c2p(-tracker.get_value(), tracker.get_value()**2),
                                             radius=0.075, color=LEFT_COLOR).set_z_index(8))
        right_dot = always_redraw(lambda: Dot(plane.c2p(tracker.get_value(), tracker.get_value()**2),
                                              radius=0.075, color=RIGHT_COLOR).set_z_index(8))
        left_guide = always_redraw(lambda: DashedLine(
            plane.c2p(-tracker.get_value(), 0),
            plane.c2p(-tracker.get_value(), tracker.get_value()**2),
            color=LEFT_COLOR, stroke_width=2, dash_length=0.06, dashed_ratio=0.5))
        right_guide = always_redraw(lambda: DashedLine(
            plane.c2p(tracker.get_value(), 0),
            plane.c2p(tracker.get_value(), tracker.get_value()**2),
            color=RIGHT_COLOR, stroke_width=2, dash_length=0.06, dashed_ratio=0.5))
        left_arrow = Arrow(plane.c2p(-1.55, -0.33), plane.c2p(-0.45, -0.33),
                           buff=0, color=LEFT_COLOR, stroke_width=3, tip_length=0.12)
        right_arrow = Arrow(plane.c2p(1.55, -0.33), plane.c2p(0.45, -0.33),
                            buff=0, color=RIGHT_COLOR, stroke_width=3, tip_length=0.12)

        limit_equality = math(r"\lim_{x\to0}f(x)=0\ne 2=f(0)", 34)
        limit_equality.move_to([3.35, -1.53, 0])
        conclusion_box = RoundedRectangle(width=5.75, height=0.7, corner_radius=0.12,
                                          stroke_color=ALERT, stroke_width=1.7,
                                          fill_color="#2C2031", fill_opacity=1)
        conclusion_box.move_to([3.35, -2.44, 0])
        conclusion = text("f n’est pas continue en 0", 27, ALERT).move_to(conclusion_box)
        footer = text("Un point plein indique une image ; un crochet indique une extrémité exclue.",
                      18, MUTED).to_edge(DOWN, buff=0.27)

        self.add(title, subtitle, plane, axes, curve_left, curve_right, endpoints, brackets,
                 fixed_dot, fixed_label, excluded_label, divider, domain, definition,
                 left_caption, right_caption, left_guide, right_guide, left_dot, right_dot,
                 left_arrow, right_arrow, footer)
        self.wait(0.5)
        # On s'approche de 0 sans y placer un point plein sur la parabole.
        self.play(tracker.animate.set_value(0.12), run_time=2.8, rate_func=smooth)
        self.play(FadeOut(left_dot), FadeOut(right_dot), FadeOut(left_guide), FadeOut(right_guide),
                  FadeIn(left_limit), FadeIn(right_limit), run_time=0.4)
        self.play(FadeIn(limit_equality), FadeIn(conclusion_box), FadeIn(conclusion), run_time=0.4)
        self.wait(0.9)
