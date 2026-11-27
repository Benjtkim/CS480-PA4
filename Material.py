"""
Define a class to store Material information
First version in 11/08/2021

:author: micou(Zezhou Sun)
:version: 2021.1.1
"""
from __future__ import annotations

import numpy as np


class Material:
    ambient: np.ndarray | None = None
    diffuse: np.ndarray | None = None
    specular: np.ndarray | None = None
    highLight: float | int | None = None

    def __init__(self, ambient: np.ndarray | None = None,
                 diffuse: np.ndarray | None = None,
                 specular: np.ndarray | None = None,
                 highlight: float | int = 32) -> None:
        if ambient is not None:
            self.setAmbient(ambient)
        else:
            self.ambient = np.array((0, 0, 0, 0))

        if diffuse is not None:
            self.setDiffuse(diffuse)
        else:
            self.diffuse = np.array((0, 0, 0, 0))

        if specular is not None:
            self.setSpecular(specular)
        else:
            self.specular = np.array((0, 0, 0, 0))
        self.highLight = highlight

    def setAmbient(self, ambient: np.ndarray) -> None:
        if (not isinstance(ambient, np.ndarray)) or ambient.size != 4:
            raise TypeError("ambient must be a size 4 ndarray")
        self.ambient = ambient

    def setDiffuse(self, diffuse: np.ndarray) -> None:
        if (not isinstance(diffuse, np.ndarray)) or diffuse.size != 4:
            raise TypeError("diffuse must be a size 4 ndarray")
        self.diffuse = diffuse

    def setSpecular(self, specular: np.ndarray) -> None:
        if (not isinstance(specular, np.ndarray)) or specular.size != 4:
            raise TypeError("specular must be a size 4 ndarray")
        self.specular = specular

    def setHighlight(self, highLight: float | int) -> None:
        if not (isinstance(highLight, int) or isinstance(highLight, float)):
            print(type(highLight))
            raise TypeError("highLight must be a float/int")
        self.highLight = highLight

    def setMaterial(self, ambient: np.ndarray, diffuse: np.ndarray,
                    specular: np.ndarray, highlight: float | int) -> None:
        self.setAmbient(ambient)
        self.setDiffuse(diffuse)
        self.setSpecular(specular)
        self.setHighlight(highlight)
