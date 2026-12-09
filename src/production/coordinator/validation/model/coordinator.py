# src/production/coordinator/validation/model/coordinator.py

"""
Module: production.coordinator.validation.model.coordinator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from bootstrap import ModelValidationLoader, ValidationLoader
from domain import Model
from production import EnvelopeCoordinator, ValidationCoordinator
from transit import EnvelopeRouter, ModelCarrier, ValidationRouter
from util import LoggingLevelRouter

T = TypeVar("T", bound="Model")

class ModelValidationCoordinator(ValidationCoordinator[T], ABC, Generic[T]):
    """
    Role
        -   Coordinator

    Responsibilities:
        1.  Run different validation lines for each of an Object's subclasses.
        
    Attributes:
        loader: ValidationLoader[T]
        router: EnvelopeRouter[T]

    Provides:

    Super Class:
    """
    _router: EnvelopeRouter[T]
    _coordinator: EnvelopeCoordinator[T]
    
    def __init__(self,  router: EnvelopeRouter[T], coordinator: EnvelopeCoordinator[T]):
        """
        Args:
            router: EnvelopeRouter[T]
            coordinator: EnvelopeCoordinator[T]
        """
        super().__init__(router=router)
        self._coordinator = coordinator
    
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[ModelCarrier[T]]:
        """
        Assure a candidate is a safe ModelCarrier.

        Args:
            candidate: Any
        Returns:
            ValidationResult[MOdelCarrier[T]]
        Raises:
            ModelValidationCoordinatorException
        """
        pass




    