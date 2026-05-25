import MaterialX.PyMaterialXCore
import MaterialX.PyMaterialXGenShader
import typing

class EsslShaderGenerator(GlslShaderGenerator):
    """An ESSL (OpenGL ES Shading Language) shader generator."""
    def __init__(self, *args, **kwargs) -> None:
        """Initialize self.  See help(type(self)) for accurate signature."""
    @staticmethod
    def create() -> MaterialX.PyMaterialXGenShader.ShaderGenerator:
        """create() -> MaterialX.PyMaterialXGenShader.ShaderGenerator"""
    def generate(self, arg0: str, arg1: MaterialX.PyMaterialXCore.Element, arg2: MaterialX.PyMaterialXGenShader.GenContext) -> MaterialX.PyMaterialXGenShader.Shader:
        """generate(self: MaterialX.PyMaterialXGenGlsl.EsslShaderGenerator, arg0: str, arg1: MaterialX.PyMaterialXCore.Element, arg2: MaterialX.PyMaterialXGenShader.GenContext) -> MaterialX.PyMaterialXGenShader.Shader"""
    def getTarget(self) -> str:
        """getTarget(self: MaterialX.PyMaterialXGenGlsl.EsslShaderGenerator) -> str

        Return a unique identifier for the target this generator is for.
        """
    def getVersion(self) -> str:
        """getVersion(self: MaterialX.PyMaterialXGenGlsl.EsslShaderGenerator) -> str

        Return the version string for the ESSL version this generator is for.
        """

class GlslResourceBindingContext(MaterialX.PyMaterialXGenShader.HwResourceBindingContext):
    """Class representing a resource binding for Glsl shader resources."""
    def __init__(self, arg0: typing.SupportsInt, arg1: typing.SupportsInt) -> None:
        """__init__(self: MaterialX.PyMaterialXGenGlsl.GlslResourceBindingContext, arg0: typing.SupportsInt, arg1: typing.SupportsInt) -> None"""
    @staticmethod
    def create(arg0: typing.SupportsInt, arg1: typing.SupportsInt) -> GlslResourceBindingContext:
        """create(arg0: typing.SupportsInt, arg1: typing.SupportsInt) -> MaterialX.PyMaterialXGenGlsl.GlslResourceBindingContext"""
    def emitDirectives(self, arg0: MaterialX.PyMaterialXGenShader.GenContext, arg1: MaterialX.PyMaterialXGenShader.ShaderStage) -> None:
        """emitDirectives(self: MaterialX.PyMaterialXGenGlsl.GlslResourceBindingContext, arg0: MaterialX.PyMaterialXGenShader.GenContext, arg1: MaterialX.PyMaterialXGenShader.ShaderStage) -> None"""
    def emitResourceBindings(self, arg0: MaterialX.PyMaterialXGenShader.GenContext, arg1: MaterialX.PyMaterialXGenShader.VariableBlock, arg2: MaterialX.PyMaterialXGenShader.ShaderStage) -> None:
        """emitResourceBindings(self: MaterialX.PyMaterialXGenGlsl.GlslResourceBindingContext, arg0: MaterialX.PyMaterialXGenShader.GenContext, arg1: MaterialX.PyMaterialXGenShader.VariableBlock, arg2: MaterialX.PyMaterialXGenShader.ShaderStage) -> None"""

class GlslShaderGenerator(MaterialX.PyMaterialXGenShader.HwShaderGenerator):
    """Base class for GLSL (OpenGL Shading Language) code generation.

    A generator for a specific GLSL target should be derived from this class."""
    def __init__(self, *args, **kwargs) -> None:
        """Initialize self.  See help(type(self)) for accurate signature."""
    @staticmethod
    def create() -> MaterialX.PyMaterialXGenShader.ShaderGenerator:
        """create() -> MaterialX.PyMaterialXGenShader.ShaderGenerator"""
    def generate(self, arg0: str, arg1: MaterialX.PyMaterialXCore.Element, arg2: MaterialX.PyMaterialXGenShader.GenContext) -> MaterialX.PyMaterialXGenShader.Shader:
        """generate(self: MaterialX.PyMaterialXGenGlsl.GlslShaderGenerator, arg0: str, arg1: MaterialX.PyMaterialXCore.Element, arg2: MaterialX.PyMaterialXGenShader.GenContext) -> MaterialX.PyMaterialXGenShader.Shader

        Generate a shader starting from the given element, translating the element and all dependencies upstream into shader code.
        """
    def getTarget(self) -> str:
        """getTarget(self: MaterialX.PyMaterialXGenGlsl.GlslShaderGenerator) -> str

        Return a unique identifier for the target this generator is for.
        """
    def getVersion(self) -> str:
        """getVersion(self: MaterialX.PyMaterialXGenGlsl.GlslShaderGenerator) -> str

        Return the version string for the GLSL version this generator is for.
        """

class VkShaderGenerator(GlslShaderGenerator):
    """A Vulkan GLSL shader generator."""
    def __init__(self, *args, **kwargs) -> None:
        """Initialize self.  See help(type(self)) for accurate signature."""
    @staticmethod
    def create() -> MaterialX.PyMaterialXGenShader.ShaderGenerator:
        """create() -> MaterialX.PyMaterialXGenShader.ShaderGenerator"""
    def generate(self, arg0: str, arg1: MaterialX.PyMaterialXCore.Element, arg2: MaterialX.PyMaterialXGenShader.GenContext) -> MaterialX.PyMaterialXGenShader.Shader:
        """generate(self: MaterialX.PyMaterialXGenGlsl.VkShaderGenerator, arg0: str, arg1: MaterialX.PyMaterialXCore.Element, arg2: MaterialX.PyMaterialXGenShader.GenContext) -> MaterialX.PyMaterialXGenShader.Shader"""
    def getTarget(self) -> str:
        """getTarget(self: MaterialX.PyMaterialXGenGlsl.VkShaderGenerator) -> str

        Return a unique identifier for the target this generator is for.
        """
    def getVersion(self) -> str:
        """getVersion(self: MaterialX.PyMaterialXGenGlsl.VkShaderGenerator) -> str

        Return the version string for the GLSL version this generator is for.
        """

class WgslShaderGenerator(GlslShaderGenerator):
    """WGSL Flavor of Vulkan GLSL shader generator."""
    def __init__(self, *args, **kwargs) -> None:
        """Initialize self.  See help(type(self)) for accurate signature."""
    @staticmethod
    def create() -> MaterialX.PyMaterialXGenShader.ShaderGenerator:
        """create() -> MaterialX.PyMaterialXGenShader.ShaderGenerator"""
    def generate(self, arg0: str, arg1: MaterialX.PyMaterialXCore.Element, arg2: MaterialX.PyMaterialXGenShader.GenContext) -> MaterialX.PyMaterialXGenShader.Shader:
        """generate(self: MaterialX.PyMaterialXGenGlsl.WgslShaderGenerator, arg0: str, arg1: MaterialX.PyMaterialXCore.Element, arg2: MaterialX.PyMaterialXGenShader.GenContext) -> MaterialX.PyMaterialXGenShader.Shader"""
    def getTarget(self) -> str:
        """getTarget(self: MaterialX.PyMaterialXGenGlsl.WgslShaderGenerator) -> str"""
    def getVersion(self) -> str:
        """getVersion(self: MaterialX.PyMaterialXGenGlsl.WgslShaderGenerator) -> str"""
