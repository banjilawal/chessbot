# src/production/manager/validation/manager.py

"""
Module: production.manager.validation.manager
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from bootstrap import ValidationLoader
from production import ProductionManager
from transit import EntityCarrier, ValidationRouter
from util import LoggingLevelRouter

T = TypeVar("T", bound="ValidationResult")

class ValidationManager(ProductionManager[T], ABC, Generic[T]):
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
    _loader: ValidationLoader[T]
    _router: ValidationRouter[T]
    
    def __init__(self, loader: ValidationLoader[T], router: ValidationRouter[T]):
        """
        Args:
            loader: ValidationLoader[T]
            router: ValidationRouter[T]
        """
        super().__init__(loader=loader, router=router)
        self._loader = loader
        self._router = router
    
    @property
    def loader(self) -> ValidationLoader:
        return self._loader
    
    @property
    def router(self) -> ValidationRouter:
        return self._router
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[EntityCarrier[T]]:
        """
        Assure a candidate is a safe Carrier.

        Args:
            candidate: Any
        Returns:
            ValidationResult[Carrier[T]]
        Raises:
            ValidationManagerException
        """
        pass




    