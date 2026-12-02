"""
Define displayable cube here. Current version only uses VBO
First version in 10/20/2021

:author: micou(Zezhou Sun), Daniel Scrivener
:version: 2025.11.11
"""
from __future__ import annotations

from Displayable import Displayable
from GLBuffer import VAO, VBO, EBO
import numpy as np
import ColorType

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


class DisplayableCube(Displayable):
    vao: VAO | None = None
    vbo: VBO | None = None
    ebo: EBO | None = None
    shaderProg: object | None = None

    vertices: np.ndarray | None = None  # array to store vertices information
    indices: np.ndarray | None = None  # stores triangle indices to vertices

    # stores current cube's information, read-only
    length: float | None = None
    width: float | None = None
    height: float | None = None
    color: ColorType.ColorType | None = None

    def __init__(self, shaderProg: object, length: float = 1, width: float = 1,
                 height: float = 1,
                 color: ColorType.ColorType = ColorType.SOFTBLUE) -> None:
        super(DisplayableCube, self).__init__()
        self.shaderProg = shaderProg
        self.shaderProg.use()

        self.vao = VAO()
        self.vbo = VBO()  # vbo can only be initiate with glProgram activated
        self.ebo = EBO()

        self.generate(length, width, height, color)

    def generate(self, length: float = 1, width: float = 1, height: float = 1,
                 color: ColorType.ColorType | None = None) -> None:
        self.length = length
        self.width = width
        self.height = height
        self.color = color

        self.vertices = np.zeros([36, 11])
        vl = np.array([
            # back face
            -length/2, -width/2, -height/2, 0, 0, -1, *color,
            -length/2, width/2, -height/2, 0, 0, -1, *color,
            length/2, width/2, -height/2, 0, 0, -1, *color,
            -length / 2, -width / 2, -height / 2, 0, 0, -1, *color,
            length / 2, width / 2, -height / 2, 0, 0, -1, *color,
            length/2, -width/2, -height/2, 0, 0, -1, *color,
            # front face
            -length/2, -width/2, height/2, 0, 0, 1, *color,
            length/2, -width/2, height/2, 0, 0, 1, *color,
            length/2, width/2, height/2, 0, 0, 1, *color,
            -length / 2, -width / 2, height / 2, 0, 0, 1, *color,
            length / 2, width / 2, height / 2, 0, 0, 1, *color,
            -length/2, width/2, height/2, 0, 0, 1, *color,
            # left face
            -length/2, -width/2, -height/2, -1, 0, 0, *color,
            -length/2, -width/2, height/2, -1, 0, 0, *color,
            -length/2, width/2, height/2, -1, 0, 0, *color,
            -length / 2, -width / 2, -height / 2, -1, 0, 0, *color,
            -length / 2, width / 2, height / 2, -1, 0, 0, *color,
            -length/2, width/2, -height/2, -1, 0, 0, *color,
            # right face
            length/2, -width/2, height/2, 1, 0, 0, *color,
            length/2, -width/2, -height/2, 1, 0, 0, *color,
            length/2, width/2, -height/2, 1, 0, 0, *color,
            length / 2, -width / 2, height / 2, 1, 0, 0, *color,
            length / 2, width / 2, -height / 2, 1, 0, 0, *color,
            length/2, width/2, height/2, 1, 0, 0, *color,
            # top face
            -length/2, width/2, height/2, 0, 1, 0, *color,
            length/2, width/2, height/2, 0, 1, 0, *color,
            length/2, width/2, -height/2, 0, 1, 0, *color,
            -length / 2, width / 2, height / 2, 0, 1, 0, *color,
            length / 2, width / 2, -height / 2, 0, 1, 0, *color,
            -length/2, width/2, -height/2, 0, 1, 0, *color,
            # bot face
            -length/2, -width/2, -height/2, 0, -1, 0, *color,
            length/2, -width/2, -height/2, 0, -1, 0, *color,
            length/2, -width/2, height/2, 0, -1, 0, *color,
            -length / 2, -width / 2, -height / 2, 0, -1, 0, *color,
            length / 2, -width / 2, height / 2, 0, -1, 0, *color,
            -length/2, -width/2, height/2, 0, -1, 0, *color,
        ]).reshape((36, 9))
        self.vertices[0:36, 0:9] = vl

        # TODO 1.2: construct an EBO (self.indices) for the cube, then remove the duplicated
        # vertex data from self.vertices. Each corner still needs one copy per face, since the
        # normals differ across the cube's sharp edges.
        
        # The field self.vertices will be set to unique_vertices since the list
        # will be the vbo but filtered.
        unique_vertices = []

        # The field self.indices will be set to index_data.
        index_data = []

        # Dictionary that will map each vertex to an index.
        vertex_map = {}

        # Loop through each sampled vertex.
        for i in range(len(self.vertices)):

            # Current vertex the program is looking at.
            vertex = tuple(self.vertices[i])

            # If the vertex is already in the dictionary, append
            # its index to index_data.
            if vertex in vertex_map:
                index_data.append(vertex_map[vertex])

            # If the vertex wasn't already in the dictionary,
            # its index value when added to vertex_map will be 
            # len(unique_vertices), since it hasn't been added to 
            # unique_vertices yet. After adding it to 
            # vertex_map, add its index to index_data
            # and then the vertex itself to unique_vertices.
            else:
                vertex_map[vertex] = len(unique_vertices)
                index_data.append(len(unique_vertices))
                unique_vertices.append(self.vertices[i])
        self.vertices = np.array(unique_vertices)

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
