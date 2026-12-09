# src/production/coordinator/collision/coordinator.py

"""
Module: production.coordinator.collision.coordinator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import CollisionReport
from collection import Stack
from environment import CollisionDetector
from util import LoggingLevelRouter

T = TypeVar("T")


class CollisionCoordinator(ABC, Generic[T]):
    """
    Role
        - Integrity, Consistency Maintenance

    Responsibilities:
        1.  Detect if an insert breaks a collection's uniqueness constraint.

    Attributes:
        detector: CollisionDetector[T]

    Provides:
        -   def execute(item: T, collection: Stack[T]) -> CollisionReport
        
    Super Class:
    """

    _detector: CollisionDetector[T]
    
    def __init__(self, detector: CollisionDetector[T]):
        """
        Args:
            detector: CollisionDetector[T]
        """
        self._detector = detector

    @property
    def detector(self) -> CollisionDetector[T]:
        return self._detector
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, item: T, collection: Stack[T]) -> CollisionReport:
        """
        Assure the item will be unique in the collection.
        Args:
            item: T
            collection: Stack[T]
        Returns:
           CollisionReport
        Raises:
            CollisionCoordinatorException
        """
        pass