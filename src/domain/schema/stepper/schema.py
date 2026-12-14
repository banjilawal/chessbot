# src/domain/schema/destination/schema.py

"""
Module: domain.schema.destination.schema
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from enum import Enum

from domain import Schema


class QuadrantStepFunction(Schema, Enum):
    """
    Role:
        -   Metadata

    Responsibilities:
        1.  Static information for defining linear function for traversing a Quadrant.

    Attributes:
        orientation: str
        x_step: int
        slope: int

    Provides:

    Super Class:
        Schema
    """
    
    def __new__(
            cls,
            orientation: str,
            x_step: int,
            slope: int
    ):
        """
        Args:
            orientation: str
            x_step: int
            slope: int
        """
        obj = object.__new__(cls)
        obj._orientation = orientation
        obj._x_step = x_step
        obj._slope = slope
        return obj
    
    NORTHWEST = ("northwest", -1, -1)
    NORTHEAST = ("northeast", 1, -1)
    SOUTHEAST = ("southeast", 1, 1)
    SOUTHWEST = ("southwest", -1, 1)
    
    @property
    def orientation(self) -> str:
        return self._orientation
    
    @property
    def x_step(self) -> int:
        return self._x_step
    
    @property
    def slope(self) -> int:
        return self._slope



 