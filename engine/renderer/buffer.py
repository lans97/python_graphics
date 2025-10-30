from enum import Enum
from typing import Any, Self
import wgpu


class ShaderDataType(Enum):
    Noty = 0
    Float = 1
    Float2 = 2
    Float3 = 3
    Float4 = 4
    Mat3 = 5
    Mat4 = 6
    Int = 7
    Int2 = 8
    Int3 = 9
    Int4 = 10
    Bool = 11

    def size(self) -> int:
        if self is ShaderDataType.Float:
            return 4
        if self is ShaderDataType.Float2:
            return 2 * 4
        if self is ShaderDataType.Float3:
            return 3 * 4
        if self is ShaderDataType.Float4:
            return 4 * 4
        if self is ShaderDataType.Mat3:
            return 9 * 4
        if self is ShaderDataType.Mat4:
            return 16 * 4
        if self is ShaderDataType.Int:
            return 4
        if self is ShaderDataType.Int2:
            return 4 * 2
        if self is ShaderDataType.Int3:
            return 4 * 3
        if self is ShaderDataType.Int4:
            return 4 * 4
        if self is ShaderDataType.Bool:
            return 1
        return 0


class BufferElement:
    name: str
    data_type: ShaderDataType
    size: int
    offset: int
    normalized: bool

    def __init__(
        self, name: str, data_type: ShaderDataType, normalized: bool = False
    ) -> None:
        self.name = name
        self.data_type = data_type
        self.size = self.data_type.size()
        self.offset = 0
        self.normalized = normalized

    def component_count(self) -> int:
        if self.data_type is ShaderDataType.Float:
            return 1
        if self.data_type is ShaderDataType.Float2:
            return 2
        if self.data_type is ShaderDataType.Float3:
            return 3
        if self.data_type is ShaderDataType.Float4:
            return 4
        if self.data_type is ShaderDataType.Mat3:
            return 3
        if self.data_type is ShaderDataType.Mat4:
            return 4
        if self.data_type is ShaderDataType.Int:
            return 1
        if self.data_type is ShaderDataType.Int2:
            return 2
        if self.data_type is ShaderDataType.Int3:
            return 3
        if self.data_type is ShaderDataType.Int4:
            return 4
        if self.data_type is ShaderDataType.Bool:
            return 1
        return 0


class BufferLayout:
    _elements: list[BufferElement]
    _stride: int

    def __init__(self, elements: list[BufferElement]) -> None:
        self._elements = elements
        self.compute_offsets_and_stride()

    def compute_offsets_and_stride(self) -> None:
        offset = 0
        self._stride = 0
        for element in self._elements:
            element.offset = offset
            offset += element.size
            self._stride = element.size


class VertexBuffer:
    id_: int | None = None
    layout: BufferLayout | None=None

    def __init__(self, vertices: list[float], size: int) -> None:
        pass

    def bind(self) -> None:
        pass

    def unbind(self) -> None:
        pass

    def set_data(self) -> None:
        pass

    def get_layout(self) -> BufferLayout:
        return BufferLayout([])

    def set_layout(self, layout: BufferLayout) -> None:
        pass

    @classmethod
    def create_sized(cls, size: int) -> None:
        pass

    @classmethod
    def from_vertices(cls, vertices: list[float], size: int) -> None:
        pass

class IndexBuffer:
    data: list[int]
    length: int

    def __init__(self, data: list[int]) -> None:
        self.data = data
        self.length = len(data)

    def bind(self) -> None:
        pass

    def unbind(self) -> None:
        pass

    def get_count(self) -> int: return 0

    @classmethod
    def create(cls, indices: list[int], count: int) -> None:
        pass
