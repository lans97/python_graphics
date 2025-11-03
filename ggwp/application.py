from rendercanvas import BaseRenderCanvas
from rendercanvas.auto import RenderCanvas

from engine.renderer import Renderer


class Application:
    renderer: Renderer
    title: str
    width: int
    height: int

    def __init__(self, title: str | None = None, size: tuple[int, int] | None = None) -> None:
        self.title = title or "Engine"
        if size is not None:
            self.width = size[0] or 640
            self.height = size[1] or 480
        else:
            self.width = 640
            self.width = 480

        self.renderer = Renderer()
