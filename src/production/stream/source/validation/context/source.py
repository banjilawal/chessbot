# src/production/stream/source/context/source.py

"""
Module: production.stream.source.context.source
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar, cast

from artifcat import ValidationResult
from bootstrap import ContextValidationLoader
from domain import Context
from production import Source
from util import LoggingLevelRouter

T = TypeVar("T", bound="Context")

class ContextSource(Source[T], ABC, Generic[T]):
    """
    Role
        -   Integrity, Consistency Maintenance

    Responsibilities:
        1.  Runs safety checks on root (super) class properties.
        2.  Send the ProductValidation containing verified super class properties
            and the validation_trace for its client validators.

    Attributes:
        loader: ValidationLoader

    Provides:
        -   def execute(item: Any) -> ValidationResult[ContextProductValidation[T]]:

    Super Class:
    """
    _loader: ContextValidationLoader[T]
    
    def __init__(self, loader: ContextValidationLoader[T]):
        """
        Args:
            loader: ContextValidationLoader[T]
        """
        super().__init__(loader=loader)
        
    @property
    def loader(self) -> ContextValidationLoader[T]:
        return self._loader
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[ContextSource[T]]:
        pass

    
