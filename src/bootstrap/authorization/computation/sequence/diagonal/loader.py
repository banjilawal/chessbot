# src/bootstrap/authorization/computation/sequence/diagonal/loader.py

"""
Module: bootstrap.authorization.computation.sequence.diagonal.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import DiagonalSequenceDecision
from assurance import DiagonalSpaceValidator, SpaceValidator
from bootstrap import SequenceAuthorizationLoader
from request import DiagonalSequencePermissionRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="DiagonalSequencePermissionRequest")

class DiagonalSequenceAuthorizationLoader(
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
        space_validator: DiagonalSpaceValidator
    ):
        """
        Args:
            space_validator: DiagonalSpaceValidator
        """
        super().__init__(space_validator=space_validator)
    

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> DiagonalSequenceDecision:
        """
        Checks if the Request is the right type.

        Args:
            candidate: Any
        Returns:
           DiagonalSequenceDecision
        Raises:
            DiagonalSequenceAuthorizationLoaderException
        """
        pass