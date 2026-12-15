# src/bootstrap/validation/space/loader.py

"""
Module: bootstrap.validation.space.loader
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, Optional, TypeVar

from artifcat import ValidationResult
from assurance import NumberValidator, PrimingValidator
from microservice import VectorNodeValidationService, VectorValidationService
from space import Space

from util import LoggingLevelRouter

T = TypeVar("T", bound="Space")

class SpaceValidationLoader(ABC, Generic[T]):
    """
    Role
        -   Process Bootstrapper

    Responsibilities:
        1.  Run type safety checks on a Candidate for:
            -   SpaceValidationRequest[T]
            -   SpaceCarrier[T]
            -   SpaceBlueprint[T]

    Attributes:
            number_validator: NumberValidator
            priming_validator: PrimingValidator
            vector_validator: VectorValidationService
            vector_node_validator: VectorNodeValidationService

    Provides:
        -   def execute(item: Any) -> ValidationResult[ValidationTrace[T]]

    Super Class:
    """
    _number_validator: NumberValidator
    _priming_validator: PrimingValidator
    _vector_validator: VectorValidationService
    _vector_node_validator: VectorNodeValidationService
    
    
    def __init__(
            self,
            number_validator: Optional[NumberValidator] | None = None,
            priming_validator: Optional[PrimingValidator] | None = None,
            vector_validator: Optional[VectorValidationService] | None = None,
            vector_node_validator: Optional[VectorNodeValidationService] | None = None,
    ):
        """
        Args:
            number_validator: Optional[NumberValidator]
            priming_validator: Optional[PrimingValidator]
            vector_validator: Optional[VectorValidationService]
            vector_node_validator: Optional[VectorNodeValidationService]
        """
        self._number_validator = number_validator or NumberValidator()
        self._priming_validator = priming_validator or PrimingValidator()
        self._vector_validator = vector_validator or VectorValidationService()
        self._vector_node_validator = vector_node_validator or VectorNodeValidationService()
        
    @property
    def number_validator(self) -> NumberValidator:
        return self._number_validator
    
    @property
    def priming_validator(self) -> PrimingValidator:
        return self._priming_validator
    
    @property
    def vector_validator(self) -> VectorValidationService:
        return self._vector_validator
    
    @property
    def vector_node_validator(self) -> VectorNodeValidationService:
        return self._vector_node_validator
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, bootstrap: Any) -> ValidationResult[T]:
        """
        Extract a safe SpaceBlueprint from the candidate.
        Args:
            bootstrap: Any
        Returns:
            ValidationResult[T]
        Raises:
            SpaceValidationLoaderException
        """
        pass