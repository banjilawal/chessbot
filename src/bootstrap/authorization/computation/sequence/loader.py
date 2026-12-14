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
        SequenceAuthorizationLoader
    """
    _vector_validator: VectorValidationService
    _axis_projection_authorizer: AxisProjectionAuthorizationLoader
    _quadrant_projection_authorizer: QuadrantProjectionAuthorizationLoader
    
    def __init__(
            self,
            vector_validator: Optional[VectorValidationService] | None = None,
            axis_projection_authorizer: Optional[AxisProjectionAuthorizationLoader] | None = None,
            quadrant_projection_authorizer: Optional[QuadrantProjectionAuthorizationLoader] | None = None,
    ):
        """
        Args:
            vector_validator: Optional[VectorValidationService]
            axis_projection_authorizer: Optional[AxisProjectionAuthorizationLoader]
            quadrant_projection_authorizer: Optional[QuadrantProjectionAuthorizationLoader]        
        """
        super().__init__()
        self._vector_validator = vector_validator or VectorValidationService()
        self._axis_projection_authorizer = (
                axis_projection_authorizer or AxisProjectionAuthorizationLoader()
        )
        self._quadrant_projection_authorizer = (
                quadrant_projection_authorizer or QuadrantProjectionAuthorizationLoader()
        )
    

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