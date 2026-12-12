# src/bootstrap/authorization/loader.py

"""
Module: bootstrap.authorization.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import CrudDecision
from bootstrap import AuthorizationLoader
from microservice import ValidationService
from request import CrudPermissionRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="CrudPermissionRequest")

class CrudAuthorizationLoader(
    AuthorizationLoader[T], ABC, Generic[T]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a CrudAuthorization module.

    Attributes:
        validation_service: ValidationService

    Provides:
        -   def execute(candidate: Any) -> CrudDecision

    Super Class:
        AuthorizationLoader
    """
    _validation_service: ValidationService
    
    def __init__(self, validation_service: ValidationService):
        """
        Args:
            validation_service: ValidationService
        """
        super().__init__()
        self._validation_service = validation_service
    
    @property
    def validation_service(self) -> ValidationService:
        return self._validation_service
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> CrudDecision:
        """
        Validates and type checks the candidate and its contents for the CrudPermitter.
        
        Action:
            1.  Send an exception chain in the Decision denial if either;
                    -   the request is null.
                    -   the wrong type.
            2.  Otherwise, send an approval.
        Args:
            candidate: Any
        Returns:
           CrudDecision
        Raises:
            CrudAuthorizationLoader
        """
        pass