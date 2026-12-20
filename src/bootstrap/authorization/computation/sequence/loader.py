# src/bootstrap/authorization/sequence/loader.py

"""
Module: bootstrap.authorization.sequence.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, Optional, TypeVar

from artifcat import SequenceDecision
from assurance import NumberValidator, PrimingValidator, SpaceValidator
from bootstrap import ComputationAuthorizationLoader
from microservice import VectorNodeValidationService, VectorValidationService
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
        1.  Ensure the correct Request type is loaded into a ModelAuthorizer
        
    Attributes:
        vector_validator: VectorValidationService
        axial_projection_authorizer: AxialProjectionAuthorizationLoader
        diagonal_projection_authorizer: DiagonalProjectionAuthorizationLoader
        
    Provides:
        -   def execute(candidate: Any) -> SequenceDecision

    Super Class:
        ComputationAuthorizationLoader
    """
    _space_validator: SpaceValidator
    _vector_validator: VectorValidationService
    _vector_node_validator: VectorNodeValidationService

    
    def __init__(
            self,
            space_validator: SpaceValidator,
            vector_validator: Optional[VectorValidationService] | None = None,
            vector_node_validator: Optional[VectorNodeValidationService] | None = None,
    ):
        """
        Args:
            vector_validator: Optional[VectorValidationService]
            vector_node_validator: Optional[VectorNodeValidationService]
        """
        super().__init__()
        self._space_validator = space_validator
        self._vector_validator = vector_validator or VectorValidationService()
        self._vector_node_validator = vector_node_validator or VectorNodeValidationService()
        
    @property
    def space_validator(self) -> SpaceValidator:
        return self._space_validator
    
    @property
    def number_validator(self) -> NumberValidator:
        return self._number_validator
    
    @property
    def priming_validator(self) -> PrimingValidator:
        return self._priming_validator
    
    @property
    def vector_validator(self) -> VectorValidationService:
        return self._vector_validator
    
    @property
    def vector_node_validator(self) -> VectorNodeValidationService:
        return self._vector_node_validator
    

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