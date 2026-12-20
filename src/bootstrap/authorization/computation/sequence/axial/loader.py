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
from assurance import AxialSpaceValidator, SpaceValidator
from bootstrap import SequenceAuthorizationLoader
from request import AxialSequencePermissionRequest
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
        axial_projection_authorizer: AxialProjectionAuthorizationLoader
        diagonal_projection_authorizer: DiagonalProjectionAuthorizationLoader
        
    Provides:
        -   def execute(candidate: Any) -> SequenceDecision

    Super Class:
        SequenceAuthorizationLoader
    """
    
    def __init__(
        self,
        space_validator: AxialSpaceValidator
    ):
        """
        Args:
            space_validator: AxialSpaceValidator
        """
        super().__init__(space_validator=space_validator)
    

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