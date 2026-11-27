'''
Define extra attributes and methods supported by a scene
Created on Oct 31, 2018

:authors: micou(Zezhou Sun), Daniel Scrivener
:version: 2025.11.10

'''
from __future__ import annotations

from Component import Component
from Light import Light
from Point import Point
import numpy as np
import GLUtility

class Scene(Component):
    """
    Extends Component class. Objects that inherit from this should implement animationUpdate.
    """

    lights: list[Light] | None = None
    lightCubes: list[Component] | None = None
    shaderProg: object | None = None
    glutility: GLUtility.GLUtility | None = None
    sceneAmbient: np.ndarray | None = None

    lTransformations: list[np.ndarray] | None = None
    lRadius: float = 3
    lAngles: list[float] | None = None
    t: float = 0

    def __init__(self, shaderProg: object) -> None:
        super().__init__(Point((0, 0, 0)))

        self.shaderProg = shaderProg
        self.glutility = GLUtility.GLUtility()

        self.lTransformations = [self.glutility.translate(0, 2, 0, False),
                                 self.glutility.rotate(60, [0, 0, 1], False),
                                 self.glutility.rotate(120, [0, 0, 1], False)]
        self.lRadius = 3
        self.lAngles = [0, 0, 0]
        self.sceneAmbient = np.array([1.0, 1.0, 1.0, 1.0])
        self.t = 0

    def animationUpdate(self) -> None:
        pass
