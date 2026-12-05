# Vertical 1080x1920 Manim scene: a row of boxes, two swap places. Render: manim -ql manim-lib/array_swap.py ArraySwap
from manim import *

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.background_color = "#0b0b12"


class ArraySwap(Scene):
    def construct(self):
        vals = [3, 2, 1, 5, 6, 4]
        boxes = VGroup(*[
            VGroup(Square(side_length=1.2, color=BLUE, fill_color="#14141f", fill_opacity=1),
                   Text(str(v), font="Inter", font_size=48, color=WHITE))
            for v in vals
        ]).arrange(RIGHT, buff=0.25)
        for b in boxes:
            b[1].move_to(b[0].get_center())
        title = Text("Swap two values", font="Inter", font_size=56, color=WHITE).to_edge(UP, buff=1.2)
        self.play(FadeIn(title, shift=DOWN * 0.3), FadeIn(boxes, lag_ratio=0.15), run_time=1.5)
        self.wait(0.5)
        # swap boxes 0 and 1 by moving them past each other
        a, b = boxes[0].copy(), boxes[1].copy()
        self.add(a, b)
        self.remove(boxes[0], boxes[1])
        self.play(a.animate.shift(RIGHT * 1.45), b.animate.shift(LEFT * 1.45), run_time=1.2)
        self.wait(1.0)
