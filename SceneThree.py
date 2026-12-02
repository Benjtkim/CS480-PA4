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

class SceneThree(Scene):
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

        cylinder = Component(Point((-1.5, 0, 0)), DisplayableCylinder(shaderProg, radius=0.3, height=2, color=ColorType.SILVER))
        m1 = Material(np.array((0.0, 0.05, 0.1, 1.0)), np.array((0, 0.3, 0.6, 1)),
                      np.array((0, 0.3, 0.6, 1.0)), 64)
        cylinder.setMaterial(m1)
        cylinder.renderingRouting = "lighting"
        self.addChild(cylinder)

        cylinder2 = Component(Point((0, 0, 0)), DisplayableCylinder(shaderProg, radius=0.3, height=2, color=ColorType.SILVER))
        m2 = Material(np.array((0.0, 0.6, 0.1, 1.0)), np.array((0, 0.3, 0.7, 0.4)),
                      np.array((0, 0.3, 0.6, 1.0)), 30)
        cylinder2.setMaterial(m2)
        cylinder2.renderingRouting = "lighting"
        self.addChild(cylinder2)

        cylinder3 = Component(Point((1.5, 0, 0)), DisplayableCylinder(shaderProg, radius=0.3, height=2, color=ColorType.SILVER))
        m3 = Material(np.array((0.2, 0.6, 0.1, 1.0)), np.array((0, 0.3, 0.7, 0.4)),
                      np.array((0, 0.1, 0.6, 1.0)), 30)
        cylinder3.setMaterial(m3)
        cylinder3.renderingRouting = "lighting"
        self.addChild(cylinder3)

        sphere = Component(Point((0, -0.5, 1.3)), DisplayableSphere(shaderProg, 0.5, 36, 36, ColorType.SILVER))
        m_sphere = Material(np.array((0.0, 0.1, 0.05, 1.0)), np.array((0, 0.6, 0.3, 1)),
                      np.array((0, 0.2, 0.1, 1)), 4)
        sphere.setMaterial(m_sphere)
        sphere.renderingRouting = "lighting"
        self.addChild(sphere)

        m_gray = Material(np.array((0.1, 0.1, 0.1, 1.0)), np.array((0.2, 0.2, 0.2, 1)), np.array((0.2, 0.2, 0.2, 1.0)), 64)

        plane = Component(Point((0, -1., 0.)), DisplayableCube(shaderProg, 4, 0.1, 4, ColorType.GRAY))
        plane.setMaterial(m_gray)
        plane.renderingRouting = "lighting"
        self.addChild(plane)

        l0_pos = np.array([0., 2.0, 0.])
        l0 = Light(l0_pos, np.array([1.0, 1.0, 1.0, 1.0]), spotDirection=np.array((0.,-1.,0.)), spotAngleLimit=30, spotAngularExponent=16, spotRadialFactor=np.array((0.75, 0.05, 0.)))
        lightCube0 = Component(Point(l0_pos), DisplayableCube(shaderProg, 0.1, 0.1, 0.1, ColorType.WHITE))
        lightCube0.renderingRouting = "vertex"

        l2_pos = np.array([2.5, 0., 0.])
        l2 = Light(l2_pos, np.array([*ColorType.SOFTBLUE, 1.0]), infiniteDirection=np.array((0, 0, -1)))
        # l2 = Light(l2_pos, np.array([0, 0, 0, 1.0]))
        lightCube2 = Component(Point(l2_pos), DisplayableCube(shaderProg, 0.1, 0.1, 0.1, ColorType.SOFTBLUE))
        lightCube2.renderingRouting = "vertex"

        torus = Component(Point((0, -0.7, 0)), DisplayableTorus(shaderProg, 0.3, 0.7, 36, 36, ColorType.SILVER))
        m_torus = Material(np.array((0.1, 0., 0., 1.0)), np.array((0.3, 0.05, 0.05, 1)),
                        np.array((0.3, 0.3, 0.3, 1.0)), 64)
        torus.setMaterial(m_torus)
        torus.renderingRouting = "lighting"
        self.addChild(torus)

        torus2 = Component(Point((0, -0.4, 0)), DisplayableTorus(shaderProg, 0.3, 0.6, 36, 36, ColorType.SILVER))
        torus2.setMaterial(m_torus)
        torus2.renderingRouting = "lighting"
        self.addChild(torus2)

        torus3 = Component(Point((0, -0.17, 0)), DisplayableTorus(shaderProg, 0.3, 0.5, 36, 36, ColorType.SILVER))
        torus3.setMaterial(m_torus)
        torus3.renderingRouting = "lighting"
        self.addChild(torus3)

        torus.rotate(90, torus.uAxis)
        torus2.rotate(90, torus.uAxis)
        torus3.rotate(90, torus.uAxis)

        torus4 = Component(Point((-1.5, -0.7, 0)), DisplayableTorus(shaderProg, 0.3, 0.7, 36, 36, ColorType.SILVER))
        torus4.setMaterial(m_torus)
        torus4.renderingRouting = "lighting"
        self.addChild(torus4)

        torus5 = Component(Point((-1.5, -0.4, 0)), DisplayableTorus(shaderProg, 0.3, 0.6, 36, 36, ColorType.SILVER))
        torus5.setMaterial(m_torus)
        torus5.renderingRouting = "lighting"
        self.addChild(torus5)

        torus6 = Component(Point((-1.5, -0.17, 0)), DisplayableTorus(shaderProg, 0.3, 0.5, 36, 36, ColorType.SILVER))
        torus6.setMaterial(m_torus)
        torus6.renderingRouting = "lighting"
        self.addChild(torus6)

        torus4.rotate(90, torus.uAxis)
        torus5.rotate(90, torus.uAxis)
        torus6.rotate(90, torus.uAxis)

        self.addChild(lightCube0)
        self.addChild(lightCube2)
        self.lights = [l0, l2]
        self.lightCubes = [lightCube0, lightCube2]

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
