# src/bootstrap/authorization/sequence/loader.py

"""
Module: bootstrap.authorization.sequence.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import SequenceDecision
from assurance import SpaceValidator
from bootstrap import ComputationAuthorizationLoader
from request import SequencePermissionRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="SequencePermissionRequest")

class SequenceAuthorizationLoader(
    ComputationAuthorizationLoader[T], ABC, Generic[T]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Run validation checks on a SequenceTopology applicant and its fields.
        
    Attributes:
        
    Provides:
        -   def execute(candidate: Any) -> SequenceDecision

    Super Class:
        ComputationAuthorizationLoader
    """
    _space_validator: SpaceValidator
    
    def __init__(self, space_validator: SpaceValidator):
        """
        Args:
            space_validator: SpaceValidator
        """
        super().__init__()
        self._space_validator = space_validator
        
    @property
    def space_validator(self) -> SpaceValidator:
        return self._space_validator
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> SequenceDecision:
        """
        Checks if the Request is the right type.

        Args:
            candidate: Any
        Returns:
           SequenceDecision
        Raises:
            SequenceAuthorizationLoaderException
        """
        pass