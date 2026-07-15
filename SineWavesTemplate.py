from manim import *
import numpy as np
from mobjects.heat_map_matrix import HeatMapMatrix

class SineWavesTemplate(Scene):
    def construct(self):
        self.seq_len = 16
        self.dims = 64
        rows = self.seq_len
        cols = self.dims
        positions = np.arange(rows).reshape(-1, 1)
        frequencies = np.arange(1, cols + 1).reshape(1, -1)

        def sine_values(phase):
            return np.sin((positions + 1) * frequencies * 0.45 + phase)

        def value_to_color(value):
            alpha = inverse_interpolate(-1.0, 1.0, value)
            return interpolate_color(BLUE_E, YELLOW_E, alpha)

        title = Text("HeatMapMatrix Demo", font_size=28)
        subtitle = Text("Sine values with live color updates", font_size=20, color=GRAY_B)
        header = VGroup(title, subtitle).arrange(DOWN, buff=0.12)

        matrix = HeatMapMatrix(
            sine_values(0.0),
            cell_width=0.55,
            cell_height=0.38,
            value_to_color_func=value_to_color,
            fill_opacity=0.9,
        )

        labels = VGroup(
            Text("position", font_size=20, color=GRAY_B).rotate(PI / 2),
            Text("dimension", font_size=20, color=GRAY_B),
        )
        labels[0].next_to(matrix, LEFT, buff=0.35)
        labels[1].next_to(matrix, UP, buff=0.35)

        content = VGroup(matrix, labels)
        available_height = config.frame_height - header.height - 1.0
        content.scale_to_fit_height(available_height)
        if content.width > config.frame_width - 0.8:
            content.scale_to_fit_width(config.frame_width - 0.8)

        layout = VGroup(header, content).arrange(DOWN, buff=0.3)
        layout.move_to(ORIGIN)
        layout.shift(UP * 0.1)

        phase = ValueTracker(0.0)

        def refresh_matrix(_):
            matrix.set_values(sine_values(phase.get_value()))

        matrix.add_updater(refresh_matrix)

        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(subtitle, shift=DOWN * 0.2))
        self.play(Create(matrix), FadeIn(labels))
        self.play(phase.animate.set_value(PI), run_time=3, rate_func=linear)
        self.play(phase.animate.set_value(2 * PI), run_time=3, rate_func=linear)

        matrix.remove_updater(refresh_matrix)
        self.wait()
