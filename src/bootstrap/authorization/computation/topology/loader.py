# src/bootstrap/authorization/topology/loader.py

"""
Module: bootstrap.authorization.topology.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, Optional, TypeVar

from artifcat import TopologyDecision
from bootstrap import ComputationAuthorizationLoader
from microservice import VectorValidationService

from request import TopologyPermissionRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="TopologyPermissionRequest")

class TopologyAuthorizationLoader(
    ComputationAuthorizationLoader[T], ABC, Generic[T]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a ModelAuthorizer
        
    Attributes:
        vector_validator: VectorValidationService
        
    Provides:
        -   def execute(candidate: Any) -> TopologyDecision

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

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> TopologyDecision:
        """
        Checks if the Request is the right type.

        Args:
            candidate: Any
        Returns:
           TopologyDecision
        Raises:
            TopologyAuthorizationLoaderException
        """
        pass