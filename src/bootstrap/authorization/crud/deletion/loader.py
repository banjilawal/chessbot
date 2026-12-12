# src/bootstrap/authorization/deletion/loader.py

"""
Module: bootstrap.authorization.deletion.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar, cast

from artifcat import DeletionDecision
from bootstrap import CrudAuthorizationLoader
from microservice import ContextValidationService
from request import DeletionPermissionRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="DeletionPermissionRequest")

class DeletionAuthorizationLoader(
    CrudAuthorizationLoader[T], ABC, Generic[T]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a CrudAuthorization module.
        
    Attributes:
        validation_service: ContextValidationService

    Provides:
        -   def execute(candidate: Any) -> Decision

    Super Class:
        CrudAuthorizationLoader
    """
    _validation_service: ContextValidationService
    
    def __init__(self, validation_service: ContextValidationService):
        """
        Args:
            validation_service: ValidationMicroservice
        """
        super().__init__(validation_service=validation_service)
        self._validation_service = validation_service
        
    @property
    def validation_service(self) -> ContextValidationService:
        return self._validation_service
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> DeletionDecision:
        """
        Checks if the Request is the right type.
        
        Action:
            1.  Send an exception chain in the Decision denial if either;
                    -   the request is null.
                    -   the wrong type.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           Decision
        Raises:
            DeletionAuthorizationLoaderException
        """
        pass