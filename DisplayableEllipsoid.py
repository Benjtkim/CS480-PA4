"""
Define ellipsoid here.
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

##### TODO 6/BONUS 6: Texture Mapping (required for 680, extra credit for 480)
# Requirements:
#   1. Set up each object's vertex texture coordinates (2D) in the self.vertices 9:11 columns
#   (i.e. the last two columns). The attribPointer for these columns ("aTexture") is already
#   set up for you in initialize().
#   2. Generate texture coordinates for the torus and sphere. Use "./assets/marble.jpg" for the torus and
#   "./assets/earth.jpg" for the sphere as the texture image.
#   There should be no seams in the resulting texture-mapped model.

class DisplayableEllipsoid(Displayable):
    vao: VAO | None = None
    vbo: VBO | None = None
    ebo: EBO | None = None
    shaderProg: object | None = None

    # stores current torus's information, read-only
    stacks: int = 0
    slices: int = 0
    radiusX: float = 0
    radiusY: float = 0
    radiusZ: float = 0
    color: ColorType.ColorType | None = None

    vertices: np.ndarray | None = None
    indices: np.ndarray | None = None

    def __init__(self, shaderProg: object, radiusX: float = 0.6,
                 radiusY: float = 0.3, radiusZ: float = 0.9,
                 stacks: int = 18, slices: int = 36,
                 color: ColorType.ColorType = ColorType.SOFTBLUE) -> None:
        super(DisplayableEllipsoid, self).__init__()
        self.shaderProg = shaderProg
        self.shaderProg.use()

        self.vao = VAO()
        self.vbo = VBO()  # vbo can only be initiate with glProgram activated
        self.ebo = EBO()

        self.generate(radiusX, radiusY, radiusZ, stacks, slices, color)

    def generate(self, radiusX: float = 0.6, radiusY: float = 0.3,
                 radiusZ: float = 0.9, stacks: int = 18, slices: int = 36,
                 color: ColorType.ColorType = ColorType.SOFTBLUE) -> None:
        self.radiusX = radiusX
        self.radiusY = radiusY
        self.radiusZ = radiusZ
        self.stacks = stacks
        self.slices = slices
        self.color = color

        # if doing texcoords: will need to pad one more column for slice seam,
        # to assign correct texture coord

        # Much of the following code for sampling points was given in discussion, so 
        # what was left for me to implement was the code for the normal at each point and 
        # the code for generating an ebo and deleting repeated points within the vbo.
        self.vertices = np.zeros(0)
        v_data = []
    
        for phi in np.linspace(-math.pi / 2, math.pi / 2, stacks):
            current_stack= []
            for theta in np.linspace(-math.pi, math.pi, slices + 1):
                x = radiusX * math.cos(phi) * math.cos(theta)
                y = radiusY * math.cos(phi) * math.sin(theta)
                z = radiusZ * math.sin(phi)

                # Found equations for the normal by calculating dp/d(phi) * dp/d(theta)
                normCoord1 = radiusY * radiusZ * math.cos(phi) * math.cos(phi) * math.cos(theta)
                normCoord2 = radiusX * radiusZ * math.cos(phi) * math.cos(phi) * math.sin(theta)
                normCoord3 = radiusX * radiusY * math.sin(phi) * math.cos(phi)
                vertex = [x, y, z, normCoord1, normCoord2, normCoord3, *color, 0, 0]
                current_stack.append(vertex)
            v_data.append(current_stack)

        tri_data = []
        for stack in range(stacks - 1):
            next_stack  = stack + 1
            for slice in range(slices):
                next_slice = (slice + 1)
                # tri 1: LL, UR, UL
                tri_data.append(v_data[stack][slice])
                tri_data.append(v_data[next_stack][next_slice])
                tri_data.append(v_data[next_stack][slice])
                # tri 2: LL LR, UR
                tri_data.append(v_data[stack][slice])
                tri_data.append(v_data[stack][next_slice])
                tri_data.append(v_data[next_stack][next_slice])

        self.vertices = np.array(tri_data)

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
