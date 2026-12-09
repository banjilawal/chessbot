# src/production/stream/endpoint/id/sensor.py

"""
Module: production.stream.endpoint.sensor.id.sensor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import CollisionReport
from collection import Stack
from domain import Model
from environment import AttributeSensor
from util import LoggingLevelRouter

T = TypeVar("T", bound="Model")


class IdSensor(AttributeSensor[T], ABC, Generic[T]):
    """
    Role:
        -   Sensor

    Responsibilities:
        1.  Detect if an id has already been used in a DataStruct.

    Attributes:

    Provides:
        -   def execute(attractor: int, collection: Stack[M]) -> CollisionReport

    Super Class:
        AttributeSensor
    """
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, attribute: int, stream: Stack[T]) -> CollisionReport:
        """
        Detect if the id of an item in the stream matches the attribute.

        Args:
            attribute: int
            stream: Stack[T]
        Result:
            CollisionReport
        Raises:
            IdSensorException
        """
        pass
    
