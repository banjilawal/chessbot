# src/bootstrap/validation/space/axial/loader.py

"""
Module: bootstrap.validation.space.axial.loader
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ValidationResult
from bootstrap import SpaceValidationLoader
from space import AxialSpace
from util import LoggingLevelRouter

T = TypeVar("T", bound="AxialSpace")

class AxialSpaceValidationLoader(
    SpaceValidationLoader[T], ABC, Generic[T]
):
    """
    Role
        -   Process Bootstrapper

    Responsibilities:
        1.  Run type safety checks on a Candidate for:
            -   SpaceValidationRequest[T]
            -   SpaceCarrier[T]
            -   SpaceBlueprint[T]

    Attributes:

    Provides:
        -   def execute(item: Any) -> ValidationResult[T]

    Super Class:
        SpaceValidationLoader
    """
    
    
    def __init__(self):
        """"""
        super().__init__()
    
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
            AxialSpaceValidationLoaderException
        """
        pass