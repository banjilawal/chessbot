# src/production/stream/endpoint/account/sensor.py

"""
Module: production.stream.endpoint.sensor.account.sensor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import CollisionReport
from collection import AccountStack
from domain import Account
from environment import AttributeSensor
from util import LoggingLevelRouter

T = TypeVar("T")


class AccountSensor(AttributeSensor[Account], ABC, Generic[T]):
    """
    Role:
        -   Sensor

    Responsibilities:
        1.  Detect if an attribute-value exists in the AccountStack.

    Attributes:

    Provides:
        -   def execute(attractor: T, collection: Stack[P]) -> CollisionReport

    Super Class:
        AttributeSensor
    """
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, attribute: T, stream: AccountStack) -> CollisionReport:
        """
        Detect if the attribute of an account in the stream matches the attribute.
        
        Args:
            attribute: T
            stream: AccountStack
        Result:
            CollisionReport
        Raises:
            AccountSensorException
        """
        pass
