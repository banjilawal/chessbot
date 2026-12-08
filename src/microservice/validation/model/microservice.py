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
        -   def extract_concrete_item(request: ValidationRequest[T]) -> ValidationResult[T]
        -   def extract_blueprint(request: ValidationRequest[T]) -> ValidationResult[ModelBlueprint[T]]

    Super Class:
        ValidationService
    """
    _concrete_extractor: ModelExtractor[T]
    _blueprint_extractor: ModelBlueprintExtractor[ModelBlueprint[T]]
    
    def __init__(
            self,
            concrete_extractor: ModelExtractor[T],
            blueprint_extractor: ModelBlueprintExtractor[ModelBlueprint[T]],
    ):
        """
        Args:
            concrete_extractor: ModelExtractor[T]
            blueprint_extractor: ModelBlueprintExtractor[ModelBlueprint[T]]
        """
        super().__init__()
        self._concrete_extractor = concrete_extractor
        self._blueprint_extractor = blueprint_extractor

    @abstractmethod
    @LoggingLevelRouter.monitor
    def extract_concrete_item(self, request: ValidationRequest[T]) -> ValidationResult[T]:
        pass
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def extract_blueprint(self, request: ValidationRequest[T]) -> ValidationResult[ModelBlueprint[T]]:
        pass