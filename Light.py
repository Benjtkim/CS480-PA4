"""
Define a class to store light information
First version in 11/08/2021

:author: micou(Zezhou Sun)
:version: 2021.1.1
"""
from __future__ import annotations

import numpy as np

from Point import Point


class Light:
    position: np.ndarray | None
    color: np.ndarray | None

    infiniteOn: bool = False
    infiniteDirection: np.ndarray | None

    currentlyOn: bool | None
    spotOn: bool | None
    spotDirection: np.ndarray | None
    spotRadialFactor: np.ndarray | None # quadratic polynomial coeffs.
    spotAngleLimit: float | int
    spotAngularExponent: float | int

    def __init__(self, position: np.ndarray | Point | None = None,
                 color: np.ndarray | None = None,
                 infiniteDirection: np.ndarray | Point | None = None,
                 spotDirection: np.ndarray | Point | None = None,
                 spotRadialFactor: np.ndarray | None = None,
                 spotAngleLimit: float | int = 30,
                 spotAngularExponent: float | int = 1,
                 currentlyOn: bool = True) -> None:

        # The newly added currentlyOn field will track if a light is on/off.
        self.currentlyOn = currentlyOn
        # set basic light
        if position is not None:
            self.setPosition(position)
        else:
            self.position = np.array((0, 0, 0))
        if color is not None:
            self.setColor(color)
        else:
            self.color = np.array((0, 0, 0, 0))

        # init radial attenuation parameters
        if infiniteDirection is not None:
            self.infiniteOn = True
            self.setInfiniteDirection(infiniteDirection)
        else:
            self.radialOn = False
            self.infiniteDirection = np.array((0, 0, 0))

        # init spot light parameters
        if spotDirection is not None:
            self.spotOn = True
            self.setSpotDirection(spotDirection)
            self.setSpotRadialFactor(spotRadialFactor if (spotRadialFactor is not None) else np.array((1.0, 1.0, 1.0)))
        else:
            self.spotOn = False
            self.spotDirection = np.array((0, 0, 0))
            self.spotRadialFactor = np.array((0, 0, 0))
        self.setSpotAngleLimit(spotAngleLimit)
        self.setSpotAngularExponent(spotAngularExponent)

    def __repr__(self) -> str:
        return f"pos: {self.position}, color:{self.color},\
        {self.infiniteOn},{self.infiniteDirection},\
        {self.spotOn},{self.spotDirection}, {self.spotRadialFactor},{self.spotAngleLimit}"

    def setColor(self, color: np.ndarray) -> None:
        if (not isinstance(color, np.ndarray)) or color.size != 4:
            raise TypeError("color must be a size 4 ndarray")
        self.color = color

    def setPosition(self, position: np.ndarray | Point) -> None:
        if (not isinstance(position, np.ndarray)) and (not isinstance(position, Point)):
            raise TypeError("position must be ndarray/Point")
        if isinstance(position, np.ndarray):
            if position.size != 3:
                raise TypeError("position must be a size 3 ndarray")
            self.position = position
        if isinstance(position, Point):
            if position.coords.size != 3:
                raise TypeError("position must be a size 3 Point")
            self.position = position.coords

    # Helper function that will set a light on/off by negating the currentlyOn field.
    def setLightOnOff(self) -> None:
        self.currentlyOn = not self.currentlyOn

    def setInfiniteDirection(self, infiniteDirection: np.ndarray | Point) -> None:
        if (not isinstance(infiniteDirection, np.ndarray)) and (not isinstance(infiniteDirection, Point)):
            raise TypeError("infiniteDirection must be ndarray/Point")
        if isinstance(infiniteDirection, np.ndarray):
            if infiniteDirection.size != 3:
                raise TypeError("infiniteDirection must be a size 3 ndarray")
            self.infiniteDirection = infiniteDirection
        if isinstance(infiniteDirection, Point):
            if infiniteDirection.coords.size != 3:
                raise TypeError("infiniteDirection must be a size 3 Point")
            self.infiniteDirection = infiniteDirection.coords

    def setSpotRadialFactor(self, spotRadialFactor: np.ndarray) -> None:
        if (not isinstance(spotRadialFactor, np.ndarray)) or spotRadialFactor.size != 3:
            raise TypeError("spotRadialFactor must be a size 3 ndarray")
        self.spotRadialFactor = spotRadialFactor

    def setSpotAngleLimit(self, spotAngleLimit: float | int) -> None:
        if not type(spotAngleLimit) in [int, float]:
            raise TypeError("spotAngleLimit must be a int/float")
        self.spotAngleLimit = spotAngleLimit

    def setSpotAngularExponent(self, spotAngularExponent: float | int) -> None:
        if not type(spotAngularExponent) in [int, float]:
            raise TypeError("setSpotAngularExponent must be a int/float")
        self.spotAngularExponent = spotAngularExponent

    def setSpotDirection(self, spotDirection: np.ndarray | Point) -> None:
        if (not isinstance(spotDirection, np.ndarray)) and (not isinstance(spotDirection, Point)):
            raise TypeError("spotDirection must be ndarray/Point")
        if isinstance(spotDirection, np.ndarray):
            if spotDirection.size != 3:
                raise TypeError("spotDirection must be a size 3 ndarray")
            self.spotDirection = spotDirection
        if isinstance(spotDirection, Point):
            if spotDirection.coords.size != 3:
                raise TypeError("spotDirection must be a size 3 Point")
            self.spotDirection = spotDirection.coords
