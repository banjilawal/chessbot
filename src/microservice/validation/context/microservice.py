# src/microservice/validation/Context/context/microservice.py

"""
Module: microservice.validation.Context.context.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar, cast

from artifcat import ValidationResult
from domain import Context, ContextBlueprint
from microservice import ValidationService
from production import ContextBlueprintExtractor, ContextExtractor
from request import ValidationRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="Context")

class ContextValidationService(
    ValidationService[T], ABC, Generic[T]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe Context or ContextBlueprint which can be used directly.

    Attributes:
        concrete_extractor: ContextExtractor[T]
        blueprint_extractor: ContextBlueprintExtractor

    Provides:
        -   def extract_concrete_item(
                    request: ValidationRequest[T]
            ) -> ValidationResult[T]
            
        -   def extract_blueprint(
                    request: ValidationRequest[T]
            ) -> ValidationResult[ContextBlueprint[T]]

    Super Class:
        ValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: ContextExtractor[T],
            blueprint_extractor: ContextBlueprintExtractor
    ):
        """
        Args:
            concrete_extractor: ContextExtractor[T]
            blueprint_extractor: ContextBlueprintExtractor
        """
        super().__init__(
            concrete_extractor=concrete_extractor,
            blueprint_extractor=blueprint_extractor,
        )
        
    @property
    def concrete_extractor(self) -> ContextExtractor[T]:
        return super().concrete_extractor

    @property
    def blueprint_extractor(self) -> ContextBlueprintExtractor:
        return super().blueprint_extractor

    @abstractmethod
    @LoggingLevelRouter.monitor
    def extract_concrete_item(self, request: ValidationRequest[T]) -> ValidationResult[T]:
        pass
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def extract_blueprint(self, request: ValidationRequest[T]) -> ValidationResult[ContextBlueprint[T]]:
        pass