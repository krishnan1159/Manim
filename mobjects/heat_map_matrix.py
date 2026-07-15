from manim import *
import numpy as np


class HeatMapMatrix(VGroup):
    def __init__(
        self,
        values,
        cell_width=0.18,
        cell_height=0.18,
        stroke_color=GRAY,
        stroke_width=0.0,
        fill_opacity=0.85,
        value_to_color_func=None,
        **kwargs,
    ):
        super().__init__(**kwargs)
        self.values = np.array(values, dtype=float)
        if self.values.ndim != 2:
            raise ValueError("HeatMapMatrix expects a 2D array of values.")

        self.rows, self.cols = self.values.shape
        self.cell_width = cell_width
        self.cell_height = cell_height
        self.cell_stroke_color = stroke_color
        self.cell_stroke_width = stroke_width
        self.cell_fill_opacity = fill_opacity
        self.value_to_color_func = value_to_color_func or (lambda _: BLACK)

        self.cell_backgrounds = []
        self._build_grid()
        self.center()

    def _build_grid(self):
        for row in range(self.rows):
            bg_row = []
            for col in range(self.cols):
                cell = Rectangle(
                    width=self.cell_width,
                    height=self.cell_height,
                    stroke_color=self.cell_stroke_color,
                    stroke_width=self.cell_stroke_width,
                    fill_opacity=self.cell_fill_opacity,
                )
                cell.move_to(
                    col * self.cell_width * RIGHT + row * self.cell_height * DOWN
                )
                cell.set_fill(
                    self.value_to_color_func(self.values[row, col]),
                    opacity=self.cell_fill_opacity,
                )

                bg_row.append(cell)
                self.add(cell)

            self.cell_backgrounds.append(bg_row)

    def get_cell(self, row, col):
        return self.cell_backgrounds[row][col]

    def get_entry(self, row, col):
        raise AttributeError("HeatMapMatrix does not create text entries.")

    def get_entries(self):
        return VGroup()

    def get_column_cells(self, col):
        return VGroup(*(self.cell_backgrounds[row][col] for row in range(self.rows)))

    def get_column_entries(self, col):
        return VGroup()

    def set_value(self, row, col, value):
        self.values[row, col] = value
        self._update_cell_color(row, col)
        return self

    def set_column_values(self, col, values):
        column_values = np.asarray(values, dtype=float)
        if column_values.shape != (self.rows,):
            raise ValueError(f"Expected {self.rows} values for column {col}, got {len(column_values)}")

        for row, value in enumerate(column_values):
            self.set_value(row, col, value)
        return self

    def set_row_values(self, row, values):
        row_values = np.asarray(values, dtype=float)
        if row_values.shape != (self.cols,):
            raise ValueError(f"Expected {self.cols} values for row {row}, got {len(row_values)}")

        for col, value in enumerate(row_values):
            self.set_value(row, col, value)
        return self

    def set_values(self, values):
        new_values = np.asarray(values, dtype=float)
        if new_values.shape != (self.rows, self.cols):
            raise ValueError(
                f"Expected values with shape {(self.rows, self.cols)}, got {new_values.shape}"
            )

        self.values[:, :] = new_values
        self.refresh_colors()
        return self

    def refresh_colors(self):
        for row in range(self.rows):
            for col in range(self.cols):
                self._update_cell_color(row, col)
        return self

    def _update_cell_color(self, row, col):
        color = self.value_to_color_func(self.values[row, col])
        self.get_cell(row, col).set_fill(color, opacity=self.cell_fill_opacity)
        return self
