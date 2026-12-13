# src/space/step/function.py

"""
Module: space.step.function
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from request import VectorValidationRequest
from space import Axis, Space, StepFunction

T = TypeVar("T", bound="Axis")

class StepFunction(StepFunction[T], ABC, Generic[T]):
    """
    Role:
        -   LinearFunction, 2D Iteration

    Responsibilities:
        1.  Projection to the next Vector on a 2D plane.

    Attributes:

    Provides:

    Super Class:
    """
    _delta: Vector
    _terminus: