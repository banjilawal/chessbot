# src/production/stream/source/model/analyzer.py

"""
Module: production.stream.source.model.source
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar, cast

from artifcat import ValidationResult, ValidationTraceAnalysis
from bootstrap import ModelValidationLoader
from domain import Model
from production import ValidationTracer

from util import LoggingLevelRouter

T = TypeVar("T", bound="Model")

class ModelValidationTracer(ValidationTracer[T], ABC, Generic[T]):
    """
    Role
        -   Integrity, Consistency Maintenance

    Responsibilities:
        1.  Runs safety checks on root (super) class properties.
        2.  Send the ProductValidation containing verified super class properties
            and the validation_trace for its client validators.

    Attributes:
        loader: ValidationLoader[T]

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[Validation]:

    Super Class:
        Source
    """
    _loader: ModelValidationLoader[T]
    
    def __init__(self, loader: ModelValidationLoader[T]):
        """
        Args:
            loader: ModelValidationLoader[T]
        """
        super().__init__()
        self._loader = loader
        
    @property
    def loader(self) -> ModelValidationLoader[T]:
        return self._loader
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[ValidationTraceAnalysis[T]]:
        pass

    
