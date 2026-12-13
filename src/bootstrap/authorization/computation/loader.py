# src/bootstrap/authorization/computation/loader.py

"""
Module: bootstrap.authorization.computation.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, Optional, TypeVar

from artifcat import ComputationDecision
from assurance import NumberValidator
from bootstrap import AuthorizationLoader
from request import ComputationPermissionRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="ComputationPermissionRequest")

class ComputationAuthorizationLoader(
    AuthorizationLoader[T], ABC, Generic[T]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a ComputationAuthorization module.

    Attributes:
        number_validator: NumberValidator

    Provides:
        -   def execute(candidate: Any) -> ComputationDecision

    Super Class:
        ComputationAuthorizationLoader
    """
    _number_validator: NumberValidator
    
    def __init__(self, number_validator: Optional[NumberValidator] | None = None):
        """
        Args:
            number_validator: Optional[NumberValidator]
        """
        super().__init__()
        self._number_validator = number_validator or NumberValidator()
    
    @property
    def number_validator(self) -> NumberValidator:
        return self._number_validator
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ComputationDecision:
        """
        Validates and type checks the candidate and its contents for the ComputationPermitter.
        
        Action:
            1.  Send an exception chain in the Decision denial if either;
                    -   the request is null.
                    -   the wrong type.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           ComputationDecision
        Raises:
            ComputationAuthorizationLoaderException
        """
        pass