from manim import *


class HistogramExample(Scene):
    def construct(self):
        # Example data for the histogram
        data = [5, 10, 20, 8, 6, 15, 3, 12]
        max_value = max(data)

        # Define the width of each bar and spacing between them
        bar_width = 0.6
        spacing = 0.8
        bar_color = BLUE

        # Create bars for each data value
        bars = VGroup()
        for i, value in enumerate(data):
            # Create a bar with height proportional to the data value
            bar = Rectangle(
                width=bar_width,
                height=value / max_value * 4,  # Scale bars to a max height of 4 units
                fill_color=bar_color,
                fill_opacity=0.75,
            )
            bar.move_to(
                (i * spacing, value / max_value * 2 / 2, 0)
            )  # Positioning each bar
            bars.add(bar)

            # Add label below each bar
            label = Text(str(i + 1), font_size=24).next_to(bar, DOWN)
            self.add(label)

        # Title for the histogram
        title = Text("Histogram Example", font_size=36).to_edge(UP)

        # Add everything to the scene
        self.add(title)
        self.play(Create(bars))
        self.wait(2)
