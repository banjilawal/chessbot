# src/bootstrap/authorization/computation/vector/loader.py

"""
Module: bootstrap.authorization.computation.vector.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, Optional, TypeVar

from artifcat import VectorDecision
from bootstrap import ComputationAuthorizationLoader
from microservice import VectorValidationService
from request import VectorPermissionRequest

from util import LoggingLevelRouter

T = TypeVar("T", bound="VectorPermissionRequest")

class VectorAuthorizationLoader(
    ComputationAuthorizationLoader[T], ABC, Generic[T]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a ComputationAuthorization module.

    Attributes:
        vector_validator: VectorValidationService

    Provides:
        -   def execute(candidate: Any) -> VectorDecision

    Super Class:
        ComputationAuthorizationLoader
    """
    _vector_validator: VectorValidationService
    
    def __init__(
            self,
            vector_validator: Optional[VectorValidationService] | None = None,
    ):
        """
        Args:
            vector_validator: Optional[VectorValidationService]
        """
        super().__init__()
        self._vector_validator = vector_validator or VectorValidationService()
        
    @property
    def vector_validator(self) -> VectorValidationService:
        return self._vector_validator
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> VectorDecision:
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
           VectorDecision
        Raises:
            VectorAuthorizationLoaderException
        """
        pass