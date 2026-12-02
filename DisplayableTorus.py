"""
Define torus here.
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

class DisplayableTorus(Displayable):
    vao: VAO | None = None
    vbo: VBO | None = None
    ebo: EBO | None = None
    shaderProg: object | None = None

    # stores current torus's information, read-only
    nsides: int = 0
    rings: int = 0
    innerRadius: float = 0
    outerRadius: float = 0
    color: ColorType.ColorType | None = None

    vertices: np.ndarray | None = None
    indices: np.ndarray | None = None

    def __init__(self, shaderProg: object, innerRadius: float = 0.25,
                 outerRadius: float = 0.5, nsides: int = 36, rings: int = 36,
                 color: ColorType.ColorType = ColorType.SOFTBLUE) -> None:
        super(DisplayableTorus, self).__init__()
        self.shaderProg = shaderProg
        self.shaderProg.use()

        self.vao = VAO()
        self.vbo = VBO()  # vbo can only be initiate with glProgram activated
        self.ebo = EBO()

        self.generate(innerRadius, outerRadius, nsides, rings, color)

    def generate(self, innerRadius: float = 0.25, outerRadius: float = 0.5,
                 nsides: int = 36, rings: int = 36,
                 color: ColorType.ColorType = ColorType.SOFTBLUE) -> None:
        self.innerRadius = innerRadius
        self.outerRadius = outerRadius
        self.nsides = nsides
        self.rings = rings
        self.color = color

        # if doing texcoords: we need to pad one more row for both nsides and rings, to assign correct texture coord to them
        self.vertices = np.zeros(0)

        # Much of the following code for sampling points was given in discussion, so 
        # what was left to implement was the code for the normal at each point and 
        # the code for generating an ebo and deleting repeated points within the vbo.
        v_data = []
        r_axial = (innerRadius + outerRadius) / 2
        radius = (outerRadius - innerRadius) / 2
        for phi in np.linspace(-math.pi, math.pi, nsides):
            current_side = []
            for theta in np.linspace(-math.pi, math.pi, rings):
                x = (r_axial + radius * math.cos(phi)) * math.cos(theta)
                y = (r_axial + radius * math.cos(phi)) * math.sin(theta)
                z = radius * math.sin(phi)

                # Found equations for the normal by calculating dp/d(phi) * dp/d(theta).
                common_factor = radius * (r_axial + radius * math.cos(phi))
                normCoord1 = common_factor * math.cos(phi) * math.cos(theta)
                normCoord2 = common_factor * math.cos(phi) * math.sin(theta)
                normCoord3 = common_factor * math.sin(phi)
                vertex = [x, y, z, normCoord1, normCoord2, normCoord3, *color, 0, 0]
                current_side.append(vertex)
            v_data.append(current_side)

        tri_data = []
        for side in range(nsides - 1):
            next_side = side + 1
            for ring in range(rings - 1):
                    next_ring = (ring + 1)
                    # tri 1: LL, UR, UL
                    tri_data.append(v_data[side][ring])
                    tri_data.append(v_data[next_side][next_ring])
                    tri_data.append(v_data[next_side][ring])
                    # tri 2: LL LR, UR
                    tri_data.append(v_data[side][ring])
                    tri_data.append(v_data[side][next_ring])
                    tri_data.append(v_data[next_side][next_ring])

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
        # TODO/BONUS 6.1 is at here, you need to set attribPointer for texture coordinates
        # you should check the corresponding variable name in GLProgram and set the pointer
        self.vao.unbind()
