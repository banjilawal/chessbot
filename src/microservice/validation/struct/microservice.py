# src/microservice/validation/struct/microservice.py

"""
Module: microservice.validation.struct.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ValidationResult
from domain import Struct, StructBlueprint
from microservice import ValidationService
from production import StructBlueprintExtractor, StructExtractor
from request import ValidationRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="Struct")

class StructValidationService(
    ValidationService[T], ABC, Generic[T]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe Struct or StructBlueprint which can be used directly.

    Attributes:
        concrete_extractor: StructExtractor[T]
        blueprint_extractor: StructBlueprintExtractor[StructBlueprint[T]]

    Provides:
        -   def extract_concrete_item(request: ValidationRequest[T]) -> ValidationResult[T]
        -   def extract_blueprint(request: ValidationRequest[T]) -> ValidationResult[StructBlueprint[T]]

    Super Class:
        ValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: StructExtractor[T],
            blueprint_extractor: StructBlueprintExtractor
    ):
        """
        Args:
            concrete_extractor: StructExtractor[T]
            blueprint_extractor: StructBlueprintExtractor
        """
        super().__init__(
            concrete_extractor=concrete_extractor,
            blueprint_extractor=blueprint_extractor,
        )
        
    @property
    def concrete_extractor(self) -> StructExtractor[T]:
        return super().concrete_extractor

    @property
    def blueprint_extractor(self) -> StructBlueprintExtractor:
        return super().blueprint_extractor

    @abstractmethod
    @LoggingLevelRouter.monitor
    def extract_concrete_item(self, request: ValidationRequest[T]) -> ValidationResult[T]:
        pass
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def extract_blueprint(self, request: ValidationRequest[T]) -> ValidationResult[StructBlueprint[T]]:
        pass