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

from artifcat import NodeRemovalDecision
from bootstrap import DeletionAuthorizationLoader
from microservice import ContextValidationService
from request import NodeRemovalPermissionRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="NodeRemovalPermissionRequest")

class NodeRemovalAuthorizationLoader(
    DeletionAuthorizationLoader[T], ABC, Generic[T]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a CrudAuthorization module.
        
    Attributes:
        validation_service: ContextValidationService

    Provides:
        -   def execute(candidate: Any) -> NodeRemovalDecision

    Super Class:
        DeletionAuthorizationLoader
    """
    
    def __init__(self, validation_service: ContextValidationService):
        """
        Args:
            validation_service: ValidationMicroservice
        """
        super().__init__(validation_service=validation_service)
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> NodeRemovalDecision:
        """
        Checks if the Request is the right type.
        
        Args:
            candidate: Any
        Returns:
           NodeRemovalDecision
        Raises:
            NodeRemovalAuthorizationLoaderException
        """
        pass