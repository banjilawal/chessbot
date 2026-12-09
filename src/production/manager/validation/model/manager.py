# src/production/manager/validation/model/manager.py

"""
Module: production.manager.validation.model.manager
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
from production import ValidationManager
from transit import ModelCarrier, ValidationRouter
from util import LoggingLevelRouter

T = TypeVar("T", bound="Model")

class ModelValidationManager(ValidationManager[T], ABC, Generic[T]):
    """
    Role
        -   Manager

    Responsibilities:
        1.  Run different validation lines for each of an Object's subclasses.
        
    Attributes:
        loader: ValidationLoader[T]
        router: ValidationRouter[T]

    Provides:

    Super Class:
    """
    
    def __init__(self, loader: ModelValidationLoader[T], router: ValidationRouter[T]):
        """
        Args:
            loader: ModelValidationLoader[T
            router: ValidationRouter[T]
        """
        super().__init__(loader=loader, router=router)
    
    @property
    def loader(self) -> ModelValidationLoader:
        return super().loader
    
    @property
    def router(self) -> ValidationRouter:
        return super().router
    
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
            ModelValidationManagerException
        """
        pass




    