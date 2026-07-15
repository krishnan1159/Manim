from manim import *


class FitMultipleGroupsTemplate(Scene):
    def show_camera_frame(self):
        """Draw the exact visible boundary for the current render settings."""
        camera_frame = Rectangle(
            width=self.camera.frame_width,
            height=self.camera.frame_height,
            color=RED_B,
            stroke_width=2,
        )
        camera_frame.move_to(self.camera.frame_center)
        camera_frame.set_z_index(-1)
        self.add(camera_frame)
        return camera_frame

    def fit_to_frame(self, mob, width_margin=0.1, height_margin=0.1):
        # The camera is the actual visible area. It can differ from ``config``
        # when a render preset (for example, ``-ql``) changes the aspect ratio.
        max_width = self.camera.frame_width - width_margin
        max_height = self.camera.frame_height - height_margin

        mob.scale(
            min(
                max_width / mob.width,
                max_height / mob.height,
                1,
            )
        )
        return mob

    def build_fitted_layout(
        self,
        header,
        content,
        outer_margin=0.1,
        header_content_buff=0.3,
    ):
        layout = VGroup(header, content).arrange(DOWN, buff=header_content_buff)
        self.fit_to_frame(
            layout,
            width_margin=outer_margin,
            height_margin=outer_margin,
        )
        layout.move_to(ORIGIN)
        return layout

    def construct(self):
        self.show_camera_frame()

        title = Text("Fit Multiple Groups", font_size=30)
        subtitle = Text(
            "Arrange subgroups first, then scale the parent layout",
            font_size=20,
            color=GRAY_B,
        )
        header = VGroup(title, subtitle).arrange(DOWN, buff=0.12)

        group1 = VGroup(
            Text("Group 1", font_size=22, color=BLUE_B),
            Square(side_length=1.1, color=BLUE_D),
            Square(side_length=0.7, color=BLUE_E),
        ).arrange(DOWN, buff=0.2)

        group2 = VGroup(
            Text("Group 2", font_size=22, color=GREEN_B),
            Circle(radius=0.45, color=GREEN_D),
            Circle(radius=0.32, color=GREEN_E),
            Circle(radius=0.22, color=GREEN_A),
        ).arrange(RIGHT, buff=0.25)

        group3 = VGroup(
            Text("Group 3", font_size=22, color=YELLOW_B),
            Rectangle(width=2.2, height=0.5, color=YELLOW_D),
            Rectangle(width=1.6, height=0.5, color=YELLOW_E),
            Rectangle(width=1.1, height=0.5, color=YELLOW_A),
        ).arrange(DOWN, buff=0.18)

        content = VGroup(group1, group2, group3).arrange(DOWN, buff=0.45)
        layout = self.build_fitted_layout(header, content)
        fitted_header = layout[0]
        fitted_content = layout[1]

        self.play(FadeIn(fitted_header, shift=DOWN * 0.2))
        self.play(
            LaggedStart(
                FadeIn(fitted_content[0], shift=RIGHT * 0.2),
                FadeIn(fitted_content[1], shift=RIGHT * 0.2),
                FadeIn(fitted_content[2], shift=RIGHT * 0.2),
                lag_ratio=0.15,
            )
        )
        self.wait()
