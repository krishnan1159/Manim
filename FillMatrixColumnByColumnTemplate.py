from manim import *
import numpy as np

class FillMatrixColumnByColumnTemplate(Scene):
    def construct(self):
        rows = 8
        cols = 32

        # Final values you want to fill column by column
        values = np.random.randn(rows, cols)

        # Start with all zeros
        zero_matrix = np.zeros((rows, cols))

        matrix = Matrix(
            zero_matrix,
            element_to_mobject=DecimalNumber,
            element_to_mobject_config={
                "num_decimal_places": 2,
            },
            h_buff=1.2,
            v_buff=0.8,
        )

        available_width = config.frame_width - 0.8
        available_height = config.frame_height - 0.8
        scale_factor = min(
            available_width / matrix.width,
            available_height / matrix.height,
            1,
        )
        matrix.scale(scale_factor)
        matrix.move_to(ORIGIN)

        self.add(matrix)

        entries = matrix.get_entries()

        # Add background rectangles for each entry
        for entry in entries:
            entry.add_background_rectangle(color=BLACK, opacity=0.3)

        tracker = ValueTracker(0)

        # Convert 2D row/col index to Matrix entry index
        def get_entry(row, col):
            return entries[row * cols + col]

        # Color helper
        def value_to_color(x):
            return interpolate_color(BLUE, RED, x)

        # Add updaters to every entry
        for row in range(rows):
            for col in range(cols):
                entry = get_entry(row, col)
                final_value = values[row, col]

                # Column-wise fill order
                fill_index = col * rows + row

                def updater(mob, dt, row=row, col=col, final_value=final_value, fill_index=fill_index):
                    t = tracker.get_value()

                    if t >= fill_index + 1:
                        alpha = 1
                    elif t <= fill_index:
                        alpha = 0
                    else:
                        alpha = t - fill_index

                    current_value = alpha * final_value
                    mob.set_value(current_value)

                    color = value_to_color(current_value)
                    mob.background_rectangle.set_fill(color, opacity=0.6)

                entry.add_updater(updater)

        self.play(
            tracker.animate.set_value(rows * cols),
            run_time=8,
            rate_func=linear,
        )

        self.wait()
