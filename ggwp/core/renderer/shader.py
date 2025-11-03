import os
from enum import Enum, auto
from typing import Self
import re

import wgpu

WGSL_UNIFORM_RE = re.compile(
    r"@group\((\d+)\)\s*@binding\((\d+)\)\s*var<uniform>\s+(\w+)\s*:\s*(\w+)"
)


class UniformDescriptor:
    group: int
    binding: int
    name: str
    wgsl_type: str

    def __init__(self, group: int, binding: int, name: str, wgsl_type: str) -> None:
        self.group = group
        self.binding = binding
        self.name = name
        self.wgsl_type = wgsl_type



class ShaderStage(Enum):
    VERTEX = auto
    TESSELATION_CONTROL = auto
    TESSELATION_EVALUATION = auto
    GEOMETRY = auto
    FRAGMENT = auto
    COMPUTE = auto


class Shader:
    _name: str
    _stage: ShaderStage
    _filepath: str | None
    _source_code: str
    _uniform_descriptors: list[UniformDescriptor]

    def __init__(
        self,
        name: str,
        stage: ShaderStage,
        source: str,
        filepath: str | None = None,
    ) -> None:
        self._name = name
        self._stage = stage
        self._filepath = filepath
        self._source_code = source
        self._uniform_descriptors = self.reflect_uniforms()

    @classmethod
    def from_file(cls, filepath: str, stage: ShaderStage) -> Self:
        if not os.path.exists(path=filepath):
            raise FileNotFoundError(f"File {filepath} does not exist")
        if not os.path.isfile(path=filepath):
            raise FileNotFoundError(f"Path {filepath} is not a file")
        source: str = cls._read_file(filepath)
        name: str = os.path.basename(filepath)
        return cls(name, stage, source, filepath)

    @classmethod
    def from_source(cls, name: str, source: str, stage: ShaderStage) -> Self:
        return cls(name, stage, source)

    def get_name(self) -> str:
        return self._name

    @classmethod
    def _read_file(cls, filepath: str) -> str:
        contents: str
        with open(filepath, mode="r") as file:
            contents = file.read()

        return contents

    def get_wgpu_stage(self) -> int:
        match self._stage:
            case ShaderStage.VERTEX:
                return wgpu.ShaderStage.VERTEX
            case ShaderStage.FRAGMENT:
                return wgpu.ShaderStage.FRAGMENT
            case ShaderStage.COMPUTE:
                return wgpu.ShaderStage.COMPUTE
            case _:
                print(f"Shader stage {self._stage} unsuported")

        return 0

    def reflect_uniforms(self) -> list[UniformDescriptor]:
        uniforms: list[UniformDescriptor] = []
        group: str
        binding: str
        name: str
        typename: str
        for match in WGSL_UNIFORM_RE.finditer(self._source_code):
            group, binding, name, typename = match.groups()
            uniforms.append(UniformDescriptor(int(group), int(binding), name, typename))

        return uniforms

