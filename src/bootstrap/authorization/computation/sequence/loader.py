# src/bootstrap/authorization/sequence/loader.py

"""
Module: bootstrap.authorization.sequence.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from bootstrap import ComputationAuthorizationLoader
from microservice import VectorNodeValidationService, VectorValidationService
from request import SequencePermissionRequest

T = TypeVar("T", bound="SequencePermissionRequest")

class SequenceAuthorizationLoader(
    ComputationAuthorizationLoader[T], ABC, Generic[T]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a ModelAuthorizer
        
    Attributes:
        vector_validator: VectorValidationService
        axis_projection_authorizer: AxisProjectionAuthorizationLoader
        quadrant_projection_authorizer: QuadrantProjectionAuthorizationLoader
        
    Provides:
        -   def execute(candidate: Any) -> SequenceDecision

    Super Class:
        ComputationAuthorizationLoader
    """
    _vector_node_validator: VectorNodeValidationService
    _vector_validator: VectorValidationService
    
    def __init__(
            self,
            vector_validator: Optional[VectorValidationService] | None = None,
            vector_node_validator: Optional[VectorNodeValidationService] | None = None,
    ):
        """
        Args:
            vector_validator: Optional[VectorValidationService]
            vector_node_validator: Optional[VectorNodeValidationService]
        """
        super().__init__()
        self._vector_validator = vector_validator or VectorValidationService()
        self._vector_node_validator = vector_node_validator or VectorNodeValidationService()
    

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