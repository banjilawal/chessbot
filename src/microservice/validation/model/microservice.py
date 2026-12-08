# src/microservice/validation/model/microservice.py

"""
Module: microservice.validation.model.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ValidationResult
from domain import Model, ModelBlueprint
from microservice import ValidationService
from production import ModelBlueprintExtractor, ModelExtractor
from request import ValidationRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="Model")

class ModelValidationService(
    ValidationService[T], ABC, Generic[T]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe Model or ModelBlueprint which can be used directly.

    Attributes:
        concrete_extractor: ModelExtractor[T]
        blueprint_extractor: ModelBlueprintExtractor[ModelBlueprint[T]]

    Provides:
        -   def extract_concrete_item(
                    request: ValidationRequest[T]
            ) -> ValidationResult[T]
            
        -   def extract_blueprint(
                    request: ValidationRequest[T]
            ) -> ValidationResult[ModelBlueprint[T]]

    Super Class:
        ValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: ModelExtractor[T],
            blueprint_extractor: ModelBlueprintExtractor
    ):
        """
        Args:
            concrete_extractor: ModelExtractor[T]
            blueprint_extractor: ModelBlueprintExtractor
        """
        super().__init__(
            concrete_extractor=concrete_extractor,
            blueprint_extractor=blueprint_extractor,
        )
        
    @property
    def concrete_extractor(self) -> ModelExtractor[T]:
        return super().concrete_extractor

    @property
    def blueprint_extractor(self) -> ModelBlueprintExtractor:
        return super().blueprint_extractor

    @abstractmethod
    @LoggingLevelRouter.monitor
    def extract_concrete_item(self, request: ValidationRequest[T]) -> ValidationResult[T]:
        pass
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def extract_blueprint(self, request: ValidationRequest[T]) -> ValidationResult[ModelBlueprint[T]]:
        pass