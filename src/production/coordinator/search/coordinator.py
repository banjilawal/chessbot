# src/production/coordinator/validation/coordinator.py

"""
Module: production.coordinator.validation.coordinator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from exchange import SearchRequest
from production import ColliderCoordinator
from transit import EntityCarrier, ColliderRouter
from util import LoggingLevelRouter

T = TypeVar("T", bound="SearchRequest")


class SearchCoordinator(ABC, Generic[T]):
    """
    Role
        -   Search Management

    Responsibilities:
        1.  Coordinates

    Attributes:
        coordinator: ColliderCoordinator[T]
        router: ColliderRouter[T]

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[EntityCarrier[T]]:
    Super
    """
    _coordinator: ColliderCoordinator[T]
    _router: ColliderRouter[T]
    
    def __init__(
            self,
            coordinator: ColliderCoordinator[T],
            router: ColliderRouter[T],
    ):
        """
        Args:
            coordinator: ColliderCoordinator[T]
            router: ValidationRouter[T]
        """
        super().__init__()
        self._coordinator = coordinator
        self._router = router
     
    @property
    def coordinator(self) -> ColliderCoordinator[T]:
        return self._coordinator
        
    @property
    def router(self) -> ColliderRouter[T]:
        return self._router
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, item: Any) -> ValidationResult[EntityCarrier[T]]:
        """
        Verify the candidate is an EntityCarrier whose payload is safe.
        Args:
            item: Any
        Returns:
           ValidationResult[T]
        Raises:
            ValidatorException
        """
        pass
    
    
