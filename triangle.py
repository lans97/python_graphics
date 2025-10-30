import logging
from typing import Callable

import wgpu
from rendercanvas import BaseRenderCanvas
from rendercanvas.auto import RenderCanvas, loop
from wgpu.enums import TextureFormatEnum

from engine.renderer import Shader

import numpy as np

logger = logging.getLogger(__name__)

vertices = np.array([
    #  x,    y,    z,   r,   g,   b,
    -0.5, -0.5,  0.0, 1.0, 0.0, 0.0,# point 1
     0.0,  0.5,  0.0, 0.0, 1.0, 0.0,# point 2
     0.5, -0.5,  0.0, 0.0, 0.0, 1.0,# point 3
], dtype=np.float32)

def setup_drawing(
    canvas: BaseRenderCanvas,
    limits: dict[str, int | None] | None = None,
    format: TextureFormatEnum | None = None,
) -> Callable[[], None]:
    adapter = wgpu.gpu.request_adapter_sync(power_preference="high-performance")
    device = adapter.request_device_sync(required_limits=limits)

    buffer_descriptor = wgpu.BufferDescriptor(
        size=vertices.nbytes,
        usage=wgpu.BufferUsage.VERTEX | wgpu.BufferUsage.COPY_DST,
        mapped_at_creation=True,
        label="vbo1"
    )

    vertex_buffer = device.create_buffer(**buffer_descriptor)
    pos_attrib = wgpu.VertexAttribute(
        shader_location=0,
        format=wgpu.VertexFormat.float32x3,
        offset=0,
    )
    color_attrib = wgpu.VertexAttribute(
        shader_location=1,
        format=wgpu.VertexFormat.float32x3,
        offset=3*4,
    )

    vertex_buffer_layout = wgpu.VertexBufferLayout(
        array_stride=6*4,
        step_mode=wgpu.VertexStepMode.vertex,
        attributes=[pos_attrib, color_attrib],
    )

    vertex_buffer.write_mapped(vertices)
    vertex_buffer.unmap()

    context = canvas.get_context("wgpu")
    if not isinstance(context, wgpu.GPUCanvasContext):
        raise TypeError("context if of incorrect type")
    if format is None:
        format = context.get_preferred_format(device.adapter)

    context.configure(device=device, format=format)

    myShader = Shader(path="./rsc/triangle.wgsl", kind=Shader.Kind.MIX)

    shader: wgpu.GPUShaderModule = device.create_shader_module(code=myShader.source)
    pipeline_layout = device.create_pipeline_layout(bind_group_layouts=[])

    pipeline_kwargs = wgpu.RenderPipelineDescriptor(
        layout=pipeline_layout,
        vertex=wgpu.VertexState(
            module=shader,
            entry_point="vs_main",
            buffers=[vertex_buffer_layout],
        ),
        depth_stencil=None,
        multisample=None,
        fragment=wgpu.FragmentState(
            module=shader,
            entry_point="fs_main",
            targets=[
                wgpu.ColorTargetState(
                    format=format,
                    blend={"color": {}, "alpha": {}},
                )
            ],
        ),
    )

    render_pipeline = device.create_render_pipeline(**pipeline_kwargs)

    return get_draw_function(context, device, render_pipeline, vertex_buffer)

def get_draw_function(
    device: wgpu.GPUDevice,
    queue: wgpu.GPUQueue,
    context: wgpu.GPUCanvasContext,
    pipeline: wgpu.GPURenderPipeline,
    vertex_buffer: wgpu.GPUBuffer,
    num_vertices: int,
) -> Callable[[], None]:
    def draw_frame() -> None:
        current_texture = context.get_current_texture()
        command_encoder = device.create_command_encoder()

        render_pass = command_encoder.begin_render_pass(
            color_attachments=[
                wgpu.RenderPassColorAttachment(
                    view=current_texture.create_view(),
                    resolve_target=None,
                    clear_value=(0, 0, 0, 1),
                    load_op="clear",
                    store_op="store",
                )
            ],
        )

        render_pass.set_pipeline(pipeline)
        # render_pass.set_bind_group(0, no_bind_group)
        render_pass.set_vertex_buffer(0, vertex_buffer)
        render_pass.draw(num_vertices, 1, 0, 0)
        render_pass.end()
        queue.submit([command_encoder.finish()])

    return draw_frame


def main():
    canvas = RenderCanvas(size=(640, 480), title="wgpu triangle example")  # pyright: ignore[reportArgumentType]
    draw_frame = setup_drawing(canvas)
    canvas.request_draw(draw_frame)
    loop.run()


if __name__ == "__main__":
    main()
