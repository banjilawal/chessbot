# src/bootstrap/authorization/insertion/append/loader.py

"""
Module: bootstrap.authorization.insertion.append.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import NodeAppendDecision
from bootstrap import InsertionAuthorizationLoader
from microservice import NodeValidationService
from request import NodeAppendPermissionRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="NodeAppendPermissionRequest")

class NodeAppendAuthorizationLoader(
    InsertionAuthorizationLoader[T], ABC, Generic[T]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a AddAuthorizer
        
    Attributes:
        validation_service: NodeValidationService

    Provides:
        -   def execute(candidate: Any) -> NodeAppendDecision

    Super Class:
        InsertionAuthorizationLoader
    """
    
    def __init__(self, validation_service: NodeValidationService):
        super().__init__(validation_service=validation_service)
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> NodeAppendDecision:
        """
        Checks if the AddRequest is the right type and not null.
        
        Args:
            candidate: Any
        Returns:
           NodeAppendDecision
        Raises:
            NodeAppendAuthorizationLoaderException
        """
        pass