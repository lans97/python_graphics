from rendercanvas import BaseRenderCanvas
from rendercanvas.auto import RenderCanvas

class Renderer:
    def __init__(self) -> None:
        # Setup canvas, config, prepare to recieve draw data
        pass

    def begin_scene(self) -> None:
        #
        pass

    def end_scene(self) -> None:
        pass

    def flush(self) -> None:
        pass

    def draw_circle(self) -> None:
        pass

    def draw_line(self) -> None:
        pass

    def draw_rect(self) -> None:
        pass

    def draw_sprite(self) -> None:
        pass

    def get_line_width(self) -> None:
        pass

    def set_line_width(self) -> None:
        pass

    def _start_batch(self) -> None:
        pass

    def _next_batch(self) -> None:
        pass
