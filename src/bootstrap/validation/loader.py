# src/bootstrap/validation/loader.py

"""
Module: bootstrap.validation.loader
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from assurance import LayerToolkit
from bootstrap import Loader
from production import ValidationTrace
from util import LoggingLevelRouter

T = TypeVar("T")

class ValidationLoader(Loader[ValidationResult], ABC, Generic[T]):
    """
    Role
        -   Process Bootstrapper

    Responsibilities:
        1.  Run type and validation checks on Transaction approval applicant
            and its fields.

    Attributes:
        toolkit: LayerToolkit[T]

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[Trace[T]]:

    Super Class:
    """
    _toolkit: LayerToolkit[T]
    
    def __init__(self, toolkit: LayerToolkit[T]):
        """
        Args:
            toolkit: toolkit: LayerToolkit[T]
        """
        self._toolkit = toolkit
    
    @property
    def toolkit(self) -> LayerToolkit[T]:
        return self._toolkit
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, bootstrap: Any) -> ValidationResult[ValidationTrace[T]]:
        """
        Extract a safe Extract[T] from the candidate.
        Args:
            bootstrap: Any
        Returns:
            ValidationResult[Extract[T]]
        Raises:
            ValidationLoaderException
        """
        pass