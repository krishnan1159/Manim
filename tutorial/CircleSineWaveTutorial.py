from manim import *
import numpy as np


class CircleSineWaveTutorial(Scene):
    def construct(self):
        unit_radius = 1
        logger.info(f"Frame x radius = {config.frame_x_radius}")
        origin = LEFT * (config.frame_x_radius - unit_radius - 0.5)
        
        logger.info(
            f"frame_height={config.frame_height}, "
            f"frame_width={config.frame_width}, "
            f"frame_x_radius={config.frame_x_radius}, "
            f"frame_y_radius={config.frame_y_radius}, "
            f"origin={origin}")

        circle = Circle(radius=unit_radius, color=WHITE).move_to(origin)
        center_dot = Dot(origin, color=GRAY)
        circle_x_axis = Line(
            origin + LEFT * unit_radius,
            origin + RIGHT * unit_radius,
            color=GRAY,
        )
        circle_y_axis = Line(
            origin + DOWN * unit_radius,
            origin + UP * unit_radius,
            color=GRAY,
        )

        theta = ValueTracker(0)

        def moving_dot_center():
            return origin + unit_radius * np.array([
                np.cos(theta.get_value()),
                np.sin(theta.get_value()),
                0,
            ])

        moving_dot = always_redraw(
            lambda: Dot(
                moving_dot_center(),
                radius=center_dot.radius * 1.2,
                color=YELLOW,
            )
        )

        radius_line = always_redraw(
            lambda: Line(origin, moving_dot_center(),  color=YELLOW)
        )

        x_projection_line = always_redraw(
            lambda: Line(
                moving_dot_center(),
                np.array([moving_dot_center()[0], origin[1], 0]),
                color=BLUE
            )
        )


        y_projection_line = always_redraw(
            lambda: Line(
                moving_dot,
                np.array([origin[0], moving_dot.get_center()[1], 0]),
                color=GREEN
            )
        )
        

        ## Final play
        self.play(
            Create(circle),
            Create(circle_x_axis),
            Create(circle_y_axis),
            FadeIn(center_dot),
        )

        self.play(Create(radius_line),
                  Create(x_projection_line),
                  Create(y_projection_line),
                  FadeIn(moving_dot))

        self.play(theta.animate.set_value(2 * TAU), run_time=6, rate_func=linear)

        self.wait()
