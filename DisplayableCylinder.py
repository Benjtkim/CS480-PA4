"""
Define cylinder here.
First version in 11/01/2021

:author: micou(Zezhou Sun), Daniel Scrivener
:version: 2025.11.11
"""
from __future__ import annotations

from Displayable import Displayable
from GLBuffer import VAO, VBO, EBO
from Point import Point
import numpy as np
import ColorType
import math
import copy
try:
    import OpenGL

    try:
        import OpenGL.GL as gl
        import OpenGL.GLU as glu
    except ImportError:
        from ctypes import util

        orig_util_find_library = util.find_library


        def new_util_find_library(name):
            res = orig_util_find_library(name)
            if res:
                return res
            return '/System/Library/Frameworks/' + name + '.framework/' + name


        util.find_library = new_util_find_library
        import OpenGL.GL as gl
        import OpenGL.GLU as glu
except ImportError:
    raise ImportError("Required dependency PyOpenGL not present")


class DisplayableCylinder(Displayable):
    vao: VAO | None = None
    vbo: VBO | None = None
    ebo: EBO | None = None
    shaderProg: object | None = None

    # stores current torus's information, read-only
    sides: int = 0
    radius: float = 0
    height: float = 0
    color: ColorType.ColorType | None = None

    vertices: np.ndarray | None = None
    indices: np.ndarray | None = None

    def __init__(self, shaderProg: object, sides: int = 36, radius: float = 0.5,
                 height: float = 1,
                 color: ColorType.ColorType = ColorType.SOFTBLUE) -> None:
        super(DisplayableCylinder, self).__init__()
        self.shaderProg = shaderProg
        self.shaderProg.use()

        self.vao = VAO()
        self.vbo = VBO()  # vbo can only be initiate with glProgram activated
        self.ebo = EBO()

        self.generate(sides, radius, height, color)

    def generate(self, sides: int = 36, radius: float = 0.5, height: float = 1,
                 color: ColorType.ColorType = ColorType.SOFTBLUE) -> None:
        self.sides = sides
        self.radius = radius
        self.height = height
        self.color = color

        self.vertices = np.zeros(0)

        v_data = []
        self.vertices = np.zeros(0)
        bottom_center = [0, -height / 2, 0, 0, -1, 0, *color, 0, 0]
        top_center = [0, height / 2, 0, 0, 1, 0, *color, 0, 0]
        for u in np.linspace(-height / 2, height / 2, sides):
            current_stack = []
            for theta in np.linspace(-math.pi, math.pi, sides):
                x = radius * math.cos(theta)
                y = u
                z = radius * math.sin(theta)
                normCoord1 = radius * math.cos(theta)
                normCoord2 = 0
                normCoord3 = radius * math.sin(theta)
                vertex = [x, y, z, normCoord1, normCoord2, normCoord3, *color, 0, 0]
                current_stack.append(vertex)
            v_data.append(current_stack)

        tri_data = []
        for stack in range(sides - 1):
            next_stack = stack + 1

            for slice in range(sides - 1):
                next_slice = slice + 1

                # triangle 1: LL, UL, UR
                tri_data.append(v_data[stack][slice])
                tri_data.append(v_data[next_stack][slice])
                tri_data.append(v_data[next_stack][next_slice])

                # triangle 2: LL, UR, LR
                tri_data.append(v_data[stack][slice])
                tri_data.append(v_data[next_stack][next_slice])
                tri_data.append(v_data[stack][next_slice])

        for slice in range(sides - 1):
            next_slice = slice + 1

            # bottom triangle: LR, UPPER, LL
            bot_vertex1 = copy.deepcopy(v_data[0][next_slice])
            bot_vertex1[3] = 0
            bot_vertex1[4] = -1
            bot_vertex1[5] = 0
            tri_data.append(bot_vertex1)
            tri_data.append(bottom_center)
            bot_vertex3 = copy.deepcopy(v_data[0][slice])
            bot_vertex3[3] = 0
            bot_vertex3[4] = -1
            bot_vertex3[5] = 0
            tri_data.append(bot_vertex3)

            # top triangle: originally had the direction as listed
            # but it didn't work, so I swapped to this
            # must be because the normal is in the opposite direction?
            top_vertex1 = copy.deepcopy(v_data[sides - 1][slice])
            top_vertex1[3] = 0
            top_vertex1[4] = 1
            top_vertex1[5] = 0
            tri_data.append(top_vertex1)
            tri_data.append(top_center)
            top_vertex3 = copy.deepcopy(v_data[sides - 1][next_slice])
            top_vertex3[3] = 0
            top_vertex3[4] = 1
            top_vertex3[5] = 0
            tri_data.append(top_vertex3)

        self.vertices = np.array(tri_data)

        unique_verticies = []
        index_data = []
        vertex_map = {}

        for i in range(len(self.vertices)):
            vertex = tuple(self.vertices[i])

            if vertex in vertex_map:
                index_data.append(vertex_map[vertex])
            else:
                vertex_map[vertex] = len(unique_verticies)
                index_data.append(len(unique_verticies))
                unique_verticies.append(self.vertices[i])
        self.vertices = np.array(unique_verticies)

        self.indices = np.array(index_data)

    def draw(self) -> None:
        self.vao.bind()
        # TODO 1.2 is here: once self.indices is filled in, call self.ebo.draw() instead of self.vbo.draw()
        self.ebo.draw()
        self.vao.unbind()

    def initialize(self) -> None:
        """
        Remember to bind VAO before this initialization. If VAO is not bind, program might throw an error
        in systems that don't enable a default VAO after GLProgram compilation
        """
        self.vao.bind()
        self.vbo.setBuffer(self.vertices, 11)
        self.ebo.setBuffer(self.indices)

        self.vbo.setAttribPointer(self.shaderProg.getAttribLocation("aPos"),
                                  stride=11, offset=0, attribSize=3)
        self.vbo.setAttribPointer(self.shaderProg.getAttribLocation("aNormal"),
                                  stride=11, offset=3, attribSize=3)
        self.vbo.setAttribPointer(self.shaderProg.getAttribLocation("aColor"),
                                  stride=11, offset=6, attribSize=3)
        self.vbo.setAttribPointer(self.shaderProg.getAttribLocation("aTexture"),
                                  stride=11, offset=9, attribSize=2)
        self.vao.unbind()
