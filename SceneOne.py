"""
Define a fixed scene with rotating lights
This is the test scene for your illumination implementation (TODO 3 & 4): do NOT modify it.
First version in 11/08/2021

:author: micou(Zezhou Sun)
:version: 2025.11.11
"""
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

class SceneOne(Scene):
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

        cube = Component(Point((0, 0, 0)), DisplayableCube(shaderProg, 1.0, 1.0, 1.0, ColorType.SILVER))
        m1 = Material(np.array((0.0, 0.05, 0.1, 1.0)), np.array((0, 0.3, 0.6, 1)),
                      np.array((0, 0.3, 0.6, 1.0)), 64)
        cube.setMaterial(m1)
        cube.renderingRouting = "lighting"
        self.addChild(cube)

        cylinder = Component(Point((circle_pos[0][0], 0, circle_pos[0][1])), DisplayableCylinder(shaderProg, color=ColorType.SILVER))
        m_cyl = Material(np.array((0.1, 0.02, 0.01, 1.0)), np.array((0.3, 0.2, 0.1, 1)),
                        np.array((0.3, 0.2, 0.1, 1.0)), 64)
        cylinder.setMaterial(m_cyl)
        cylinder.renderingRouting = "lighting"
        self.addChild(cylinder)

        sphere = Component(Point((circle_pos[1][0], 0, circle_pos[1][1])), DisplayableSphere(shaderProg, 0.5, 36, 36, ColorType.SILVER))
        m_sphere = Material(np.array((0.0, 0.1, 0.05, 1.0)), np.array((0, 0.6, 0.3, 1)),
                      np.array((0, 0.2, 0.1, 1)), 4)
        sphere.setMaterial(m_sphere)
        sphere.renderingRouting = "lighting"
        sphere.setTexture(shaderProg, "./assets/earth.jpg")
        self.addChild(sphere)

        torus = Component(Point((circle_pos[2][0], 0, circle_pos[2][1])), DisplayableTorus(shaderProg, 0.15, 0.3, 36, 36, ColorType.SILVER))
        m_torus = Material(np.array((0.1, 0., 0., 1.0)), np.array((0.3, 0.05, 0.05, 1)),
                        np.array((0.3, 0.3, 0.3, 1.0)), 64)
        torus.setMaterial(m_torus)
        torus.setTexture(shaderProg, "./assets/marble.jpg")
        torus.renderingRouting = "lighting"
        self.addChild(torus)

        ellipsoid = Component(Point((circle_pos[3][0], 0, circle_pos[3][1])), DisplayableEllipsoid(shaderProg, radiusX = 0.6, radiusY=0.5, radiusZ=0.4, color=ColorType.SILVER))
        m_ellip = Material(np.array((0.05, 0.0, 0.1, 1.0)), np.array((0.3, 0.0, 0.6, 1)),
                              np.array((0.1, 0.0, 0.2, 1)), 4)
        ellipsoid.setMaterial(m_ellip)
        ellipsoid.renderingRouting = "lighting"
        self.addChild(ellipsoid)

        m_gray = Material(np.array((0.1, 0.1, 0.1, 1.0)), np.array((0.2, 0.2, 0.2, 1)), np.array((0.2, 0.2, 0.2, 1.0)), 64)

        sphere_textured = Component(Point((circle_pos[4][0], 0, circle_pos[4][1])), DisplayableSphere(shaderProg, 0.5, 36, 36, ColorType.SILVER))
        sphere_textured.setMaterial(m_gray)
        sphere_textured.setTexture(shaderProg, "./assets/earth.jpg")
        sphere_textured.renderingRouting = "lighting texture"
        self.addChild(sphere_textured)

        torus_textured = Component(Point((circle_pos[5][0], 0, circle_pos[5][1])), DisplayableTorus(shaderProg, 0.15, 0.3, 36, 36, ColorType.SILVER))
        torus_textured.setMaterial(m_gray)
        torus_textured.setTexture(shaderProg, "./assets/marble.jpg")
        torus_textured.renderingRouting = "lighting texture"
        self.addChild(torus_textured)

        plane = Component(Point((0, -1., 0.)), DisplayableCube(shaderProg, 4, 0.1, 4, ColorType.GRAY))
        plane.setMaterial(m_gray)
        plane.renderingRouting = "lighting"
        self.addChild(plane)

        # remove the following two lines if they help your scene match the test images
        torus.rotate(90, torus.uAxis)
        torus_textured.rotate(90, torus_textured.uAxis)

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
        l2 = Light(l2_pos, np.array([*ColorType.SOFTBLUE, 1.0]))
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
