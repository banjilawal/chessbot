# src/bootstrap/authorization/computation/sequence/axial/loader.py

"""
Module: bootstrap.authorization.computation.sequence.axial.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import AxialSequenceDecision
from bootstrap import SequenceAuthorizationLoader
from util import LoggingLevelRouter

T = TypeVar("T", bound="AxialSequencePermissionRequest")

class AxialSequenceAuthorizationLoader(
    SequenceAuthorizationLoader[T], ABC, Generic[T]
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
    
    def __init__(self):
        """
        Args:
        """
        super().__init__()

    

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> AxialSequenceDecision:
        """
        Checks if the Request is the right type.

        Args:
            candidate: Any
        Returns:
           AxialSequenceDecision
        Raises:
            AxialSequenceAuthorizationLoaderException
        """
        pass