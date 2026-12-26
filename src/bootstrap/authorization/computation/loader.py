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
from microservice import VectorValidationService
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
        1.  Run validation checks on a computation applicant and its fields.

    Attributes:
        vector_validator: VectorValidationService

    Provides:
        -   def execute(candidate: Any) -> ComputationDecision

    Super Class:
        ComputationAuthorizationLoader
    """
    _vector_validator: VectorValidationService
    
    def __init__(
        self,
        vector_validator: Optional[VectorValidationService] | None = None,
    ):
        # , number_validator: Optional[NumberValidator] | None = None):
        """
        Args:
            # number_validator: Optional[NumberValidator]
        """
        super().__init__()
        self._vector_validator = vector_validator or VectorValidationService()
        # self._number_validator = number_validator or NumberValidator()
    #
    # @property
    # def number_validator(self) -> NumberValidator:
    #     return self._number_validator
    
    @property
    def vector_validator(self) -> VectorValidationService:
        return self._vector_validator
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ComputationDecision:
        """
        1.  Run validation checks on a computation applicant and its fields.
        
        Args:
            candidate: Any
        Returns:
           ComputationDecision
        Raises:
            ComputationAuthorizationLoaderException
        """
        pass