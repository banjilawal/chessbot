# src/microservice/validation/microservice.py

"""
Module: microservice.validation.microservice
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ValidationResult
from domain import Blueprint
from microservice import Microservice
from production import BlueprintExtractor, ConcreteExtractor
from request import ValidationRequest
from util import LoggingLevelRouter

T = TypeVar("T")

class ValidationService(Microservice[ValidationResult], ABC, Generic[T]):
    """
    Role
        -   Service
        -   Integrity Maintenance

    Responsibilities:
        1.  Deliver either a safe DomainObject or Blueprint which can be used directly.

    Attributes:
        concrete_extractor: ConcreteExtractor[T]
        blueprint_extractor: ConcreteExtractor[

    Provides:
        -   def extract_concrete_item(
                    request: ValidationRequest[T]
            ) -> ValidationResult[T]
            
        -   def extract_blueprint(
                    request: ValidationRequest[T]
            ) -> ValidationResult[Blueprint[T]]

    Super Class:
        Microservice
    """
    _concrete_extractor: ConcreteExtractor[T]
    _blueprint_extractor: BlueprintExtractor
    
    def __init__(
            self,
            concrete_extractor: ConcreteExtractor[T],
            blueprint_extractor: BlueprintExtractor,
    ):
        """
        Args:
            concrete_extractor: ConcreteExtractor[T]
            blueprint_extractor: BlueprintExtractor
        """
        super().__init__()
        self._concrete_extractor = concrete_extractor
        self._blueprint_extractor = blueprint_extractor
        
    @property
    def concrete_extractor(self) -> ConcreteExtractor[T]:
        return self._concrete_extractor
    
    @property
    def blueprint_extractor(self) -> BlueprintExtractor[Blueprint[T]]:
        return self._blueprint_extractor

    @abstractmethod
    @LoggingLevelRouter.monitor
    def extract_concrete_item(self, request: ValidationRequest[T]) -> ValidationResult[T]:
        pass
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def extract_blueprint(self, request: ValidationRequest[T]) -> ValidationResult[Blueprint[T]]:
        pass