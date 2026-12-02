from __future__ import annotations

import math

import numpy as np

import ColorType
from Scene import Scene
from Component import Component
from Light import Light
from Material import Material
from Point import Point
import GLUtility

from DisplayableCube import DisplayableCube
from DisplayableEllipsoid import DisplayableEllipsoid
from DisplayableSphere import DisplayableSphere
from DisplayableCylinder import DisplayableCylinder
from DisplayableTorus import DisplayableTorus

class SceneTwo(Scene):
    lights: list[Light] | None = None
    lightCubes: list[Component] | None = None
    shaderProg: object | None = None
    glutility: GLUtility.GLUtility | None = None
    t: float | None = None

    def __init__(self, shaderProg: object) -> None:
        super().__init__(Point((0, 0, 0)))
        self.shaderProg = shaderProg
        self.glutility = GLUtility.GLUtility()
        self.t = 0

        # ambient lighting contribution from the scene
        self.sceneAmbient = np.array([1.0, 1.0, 1.0, 1.0])

        # for animation
        self.shapes_r = 1.25
        circle_pos = [[self.shapes_r * math.cos(theta), self.shapes_r * math.sin(theta)] for theta in np.linspace(0, 2 * math.pi, 6, endpoint = False)]

        cylinder = Component(Point((-1, 0, 0)), DisplayableCylinder(shaderProg, color=ColorType.SILVER))
        m1 = Material(np.array((0.0, 0.05, 0.1, 1.0)), np.array((0, 0.3, 0.6, 1)),
                      np.array((0, 0.3, 0.6, 1.0)), 64)
        cylinder.setMaterial(m1)
        cylinder.renderingRouting = "lighting"
        self.addChild(cylinder)

        cylinder2 = Component(Point((1, 0, 0)), DisplayableCylinder(shaderProg, color=ColorType.SILVER))
        m2 = Material(np.array((0.0, 0.05, 0.1, 1.0)), np.array((0, 0.3, 0.6, 1)),
                      np.array((0, 0.3, 0.6, 1.0)), 50)
        cylinder2.setMaterial(m2)
        cylinder.renderingRouting = "lighting"
        self.addChild(cylinder2)

        cube1 = Component(Point((-1, 1, 0)), DisplayableCube(shaderProg, 1.0, 1.0, 1.0, color=ColorType.SILVER))
        m_cube = Material(np.array((0.0, 0.05, 0.1, 1.0)), np.array((0, 0.3, 0.6, 1)),
                      np.array((0, 0.3, 0.6, 1.0)), 64)
        cube1.setMaterial(m_cube)
        cube1.renderingRouting = "lighting"
        self.addChild(cube1)

        cube2 = Component(Point((0, 1, 0)), DisplayableCube(shaderProg, 1.0, 1.0, 1.0, ColorType.RED))
        cube2.setMaterial(m_cube)
        cube3 = Component(Point((1, 1, 0)), DisplayableCube(shaderProg, 1.0, 1.0, 1.0, ColorType.RED))
        cube3.setMaterial(m_cube)
        cube4 = Component(Point((-1, 2, 0)), DisplayableCube(shaderProg, 1.0, 1.0, 1.0, ColorType.RED))
        cube4.setMaterial(m_cube)
        cube5 = Component(Point((0, 2, 0)), DisplayableCube(shaderProg, 1.0, 1.0, 1.0, ColorType.RED))
        cube5.setMaterial(m_cube)
        cube6 = Component(Point((1, 2, 0)), DisplayableCube(shaderProg, 1.0, 1.0, 1.0, ColorType.RED))
        cube6.setMaterial(m_cube)
        cube7 = Component(Point((-1, 3, 0)), DisplayableCube(shaderProg, 1.0, 1.0, 1.0, ColorType.RED))
        cube7.setMaterial(m_cube)
        cube8 = Component(Point((0, 3, 0)), DisplayableCube(shaderProg, 1.0, 1.0, 1.0, ColorType.RED))
        cube8.setMaterial(m_cube)
        cube9 = Component(Point((1, 3, 0)), DisplayableCube(shaderProg, 1.0, 1.0, 1.0, ColorType.RED))
        cube9.setMaterial(m_cube)
        self.addChild(cube2)
        self.addChild(cube3)
        self.addChild(cube4)
        self.addChild(cube5)
        self.addChild(cube6)
        self.addChild(cube7)
        self.addChild(cube8)
        self.addChild(cube9)


        sphere = Component(Point((0, 4, 0)), DisplayableSphere(shaderProg, 0.5, 36, 36, ColorType.SILVER))
        m_sphere = Material(np.array((0.0, 0.1, 0.05, 1.0)), np.array((0, 0.6, 0.3, 1)),
                      np.array((0, 0.2, 0.1, 1)), 4)
        sphere.setMaterial(m_sphere)
        sphere.renderingRouting = "lighting"
        self.addChild(sphere)

        cylinder3 = Component(Point((-2, 2, 0)), DisplayableCylinder(shaderProg, color=ColorType.SILVER))
        m3 = Material(np.array((0.0, 0.1, 0.05, 1.0)), np.array((0, 0.2, 0.4, 1)),
                      np.array((0, 0.3, 0.6, 1.0)), 64)
        cylinder3.setMaterial(m3)
        cylinder3.renderingRouting = "lighting"
        self.addChild(cylinder3)

        cylinder3.rotate(-30, cylinder3.wAxis)

        m_gray = Material(np.array((0.1, 0.1, 0.1, 1.0)), np.array((0.2, 0.2, 0.2, 1)), np.array((0.2, 0.2, 0.2, 1.0)), 64)

        plane = Component(Point((0, -1., 0.)), DisplayableCube(shaderProg, 4, 0.1, 4, ColorType.GRAY))
        plane.setMaterial(m_gray)
        plane.renderingRouting = "lighting"
        self.addChild(plane)

        
        cylinder4 = Component(Point((2, 2, 0)), DisplayableCylinder(shaderProg, color=ColorType.SILVER))
        m3 = Material(np.array((0.0, 0.1, 0.05, 1.0)), np.array((0, 0.2, 0.4, 1)),
                      np.array((0, 0.3, 0.6, 1.0)), 64)
        cylinder4.setMaterial(m3)
        cylinder4.renderingRouting = "lighting"
        self.addChild(cylinder4)

        cylinder4.rotate(30, cylinder4.wAxis)

        l0_pos = np.array([0., 2.0, 0.])
        l0 = Light(l0_pos, np.array([1.0, 1.0, 1.0, 1.0]), spotDirection=np.array((0.,-1.,0.)), spotAngleLimit=30, spotAngularExponent=16, spotRadialFactor=np.array((0.75, 0.05, 0.)))
        lightCube0 = Component(Point(l0_pos), DisplayableCube(shaderProg, 0.1, 0.1, 0.1, ColorType.WHITE))
        lightCube0.renderingRouting = "vertex"

        l1_pos = np.array([-2.5, 0., 0.])
        l1 = Light(l1_pos, np.array([*ColorType.SOFTRED, 1.0]))
        # l1 = Light(l1_pos, np.array([0, 0, 0, 1.0]))
        lightCube1 = Component(Point(l1_pos), DisplayableCube(shaderProg, 0.1, 0.1, 0.1, ColorType.SOFTRED))
        lightCube1.renderingRouting = "vertex"

        l2_pos = np.array([2.5, 0., 0.])
        l2 = Light(l2_pos, np.array([*ColorType.SOFTBLUE, 1.0]), infiniteDirection=np.array((0, 0, -1)))
        # l2 = Light(l2_pos, np.array([0, 0, 0, 1.0]))
        lightCube2 = Component(Point(l2_pos), DisplayableCube(shaderProg, 0.1, 0.1, 0.1, ColorType.SOFTBLUE))
        lightCube2.renderingRouting = "vertex"

        self.addChild(lightCube0)
        self.addChild(lightCube1)
        self.addChild(lightCube2)
        self.lights = [l0, l1, l2]
        self.lightCubes = [lightCube0, lightCube1, lightCube2]

    def animationUpdate(self) -> None:
        # called by Sketch.py on each frame in case you'd like to animate your scene!
        # (default state: OFF; toggle with "P")

        # if you'd like to animate your lights (update their positions)
        # you can use the following structure

        # for i, v in enumerate(self.lights):
        #     lPos = ...
        #     self.lightCubes[i].setCurrentPosition(Point(lPos))
        #     self.lights[i].setPosition(lPos)
        #     self.shaderProg.setLight(i, v)

        self.t += math.pi / 180

        self.children[0].setCurrentAngle(-((self.t * (180 / math.pi)) % 360), self.children[0].vAxis)
        angles = np.mod(np.linspace(0, 2 * math.pi, 6, endpoint = False) + self.t, 2 * math.pi)
        circle_pos = [[self.shapes_r * math.cos(theta), self.shapes_r * math.sin(theta)] for theta in angles]
        for i, child in enumerate(self.children[1:7]):
            child.setCurrentPosition(Point(circle_pos[i][0], 0, circle_pos[i][1]))

        pass

    def initialize(self) -> None:
        self.shaderProg.clearAllLights()
        self.shaderProg.setVec4("sceneAmbient", self.sceneAmbient)
        for i, v in enumerate(self.lights):
            self.shaderProg.setLight(i, v)
        super().initialize()
