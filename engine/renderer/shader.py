from enum import Enum

from wgpu import GPUDevice, GPUShaderModule

class Shader:
    class Kind(Enum):
        VERTEX = 1
        FRAGMENT = 2
        GEOMETRY = 3
        TESELLATION = 4
        COMPUTE = 5
        MIX = 0

    path: str
    source: str
    kind: Kind

    def __init__(self, path: str, kind: Kind) -> None:
        self.path = path
        self.kind = kind
        self._load_contents()

    def _load_contents(self) -> None:
        try:
            with open(self.path, mode="r") as file:
                self.source = file.read()
        except FileNotFoundError:
            print(f"Error: The file '{self.path}' was not found.")
        except Exception as e:
            print(f"Unexcpected error: {e}")

    def create_shader_module(self, device: GPUDevice) -> GPUShaderModule:
        return device.create_shader_module(code=self.source)

    def set_int(self) -> None:
        pass
    def set_int_array(self) -> None:
        pass
    def set_float(self) -> None:
        pass
    def set_float2(self) -> None:
        pass
    def set_float3(self) -> None:
        pass
    def set_float4(self) -> None:
        pass
    def set_mat4(self) -> None:
        pass
    def set_bool(self) -> None:
        pass
