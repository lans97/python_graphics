from dataclasses import dataclass
from enum import Enum, auto
from typing import Self

import wgpu


class ShaderDataType(Enum):
    _None = auto
    Float = auto
    Float2 = auto
    Float3 = auto
    Float4 = auto
    Mat3 = auto
    Mat4 = auto
    Int = auto
    Int2 = auto
    Int3 = auto
    Int4 = auto
    Bool = auto

    def size(self) -> int:
        match self:
            case ShaderDataType.Float:
                return 4
            case ShaderDataType.Float2:
                return 4 * 2
            case ShaderDataType.Float3:
                return 4 * 3
            case ShaderDataType.Float4:
                return 4 * 4
            case ShaderDataType.Mat3:
                return 4 * 3 * 3
            case ShaderDataType.Mat4:
                return 4 * 4 * 4
            case ShaderDataType.Int:
                return 4
            case ShaderDataType.Int2:
                return 4 * 2
            case ShaderDataType.Int3:
                return 4 * 3
            case ShaderDataType.Int4:
                return 4 * 4
            case ShaderDataType.Bool:
                return 1
            case _:
                return 0


@dataclass
class BufferElement:
    name: str
    data_type: ShaderDataType
    size: int
    offset: int
    normalized: bool

    def get_component_count(self) -> int:
        match self.data_type:
            case ShaderDataType.Float:
                return 1
            case ShaderDataType.Float2:
                return 2
            case ShaderDataType.Float3:
                return 3
            case ShaderDataType.Float4:
                return 4
            case ShaderDataType.Mat3:
                return 3
            case ShaderDataType.Mat4:
                return 4
            case ShaderDataType.Int:
                return 1
            case ShaderDataType.Int2:
                return 2
            case ShaderDataType.Int3:
                return 3
            case ShaderDataType.Int4:
                return 4
            case ShaderDataType.Bool:
                return 1
            case _:
                return 0

    def to_wgpu_vertex_format(self) -> str:
        match self.data_type:
            case ShaderDataType.Float:
                return wgpu.VertexFormat.float32
            case ShaderDataType.Float2:
                return wgpu.VertexFormat.float32x2
            case ShaderDataType.Float3:
                return wgpu.VertexFormat.float32x3
            case ShaderDataType.Float4:
                return wgpu.VertexFormat.float32x4
            case ShaderDataType.Mat3:
                return ""#oops more logic with wgpu-py
            case ShaderDataType.Mat4:
                return ""#oops more logic with wgpu-py
            case ShaderDataType.Int:
                return wgpu.VertexFormat.sint32
            case ShaderDataType.Int2:
                return wgpu.VertexFormat.sint32x2
            case ShaderDataType.Int3:
                return wgpu.VertexFormat.sint32x3
            case ShaderDataType.Int4:
                return wgpu.VertexFormat.sint32x4
            case ShaderDataType.Bool:
                return wgpu.VertexFormat.uint32
            case _:
                return ""


class BufferLayout:
    _elements: list[BufferElement] | None = None
    _stride: int = 0

    def __init__(self, elements: list[BufferElement] | None = None) -> None:
        self._elements = elements
        self._calculate_offsets_and_stride

    @classmethod
    def from_elements(cls, elements: list[BufferElement]) -> Self:
        return cls(elements)

    def get_stride(self) -> int:
        return 0

    def get_elements(self) -> list[BufferElement] | None:
        return self._elements

    def _calculate_offsets_and_stride(self) -> None:
        offset: int = 0
        self._stride = 0
        if self._elements is None:
            return
        for element in self._elements:
            element.offset = offset
            offset += element.size
            self._stride += element.size


class UniformBuffer:
    label: str | None = None
    size: int = 0


class VertexBuffer:
    label: str | None = None
    _layout: BufferLayout | None


class IndexBuffer:
    label: str | None = None
    count: int = 0
