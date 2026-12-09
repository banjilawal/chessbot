# src/production/stream/endpoint/sensor.py

"""
Module: production.stream.endpoint.sensor.sensor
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
from production import ProductionEndpoint
from util import LoggingLevelRouter

T = TypeVar("T", bound="Model")


class AttributeSensor(ProductionEndpoint[T], ABC, Generic[T]):
    """
    Role:
        -   Sensor

    Responsibilities:
        1.  Detect if an attribute-value exists in a Stack.

    Attributes:

    Provides:
        -   def execute(attractor: T, collection: Stack[P]) -> CollisionReport

    Super Class:
    """
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, attribute: T, stream: Stack[T]) -> CollisionReport:
        """
        Detect if the attribute of an item in the stream matches the attribute.
        
        Args:
            attribute: T
            stream: Stack[P]
        Result:
            CollisionReport
        Raises:
            AttributeSensorException
        """
        pass
