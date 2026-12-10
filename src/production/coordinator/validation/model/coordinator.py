# src/production/coordinator/validation/model/coordinator.py

"""
Module: production.coordinator.validation.model.coordinator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar, cast

from artifcat import ValidationResult
from assurance import ModelLayerToolkit
from bootstrap import ModelValidationLoader
from domain import Model
from production import ValidationCoordinator
from transit import ModelValidationRouter

T = TypeVar("T", bound="Model")

class ModelValidationCoordinator(
    ValidationCoordinator[ValidationResult], ABC, Generic[T]
):
    """
    Role
        -   Coordinator

    Responsibilities:
        1.  Run different validation lines for each of an Object's subclasses.
        
    Attributes:
        router: ModelValidationRouter[T]
        loader: ModelValidationLoader[T]
    
    Provides:

    Super Class:
        ValidationCoordinator
    """
    
    def __init__(
            self,
            router: ModelValidationRouter[T],
            loader: ModelValidationLoader[T],
    ):
        """
        Args:
            router: ModelValidationRouter[T]
            loader: ModelValidationLoader[T]
        """
        super().__init__(router=router, loader=loader)
        
    @property
    def router(self) -> ModelValidationRouter[T]:
        return super().router
    
    @property
    def loader(self) -> ModelValidationLoader[T]:
        return super().loader
    
    def execute(self, candidate: Any) -> ValidationResult:
        pass
        
    




    