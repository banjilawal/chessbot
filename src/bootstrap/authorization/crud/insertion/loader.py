# src/bootstrap/authorization/crud/insertion/loader.py

"""
Module: bootstrap.authorization.crud.insertion.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import InsertionDecision
from bootstrap import CrudAuthorizationLoader
from microservice import ValidationService
from request import InsertionPermissionRequest

from util import LoggingLevelRouter

T = TypeVar("T", bound="InsertionPermissionRequest")

class InsertionAuthorizationLoader(
    CrudAuthorizationLoader[T], ABC, Generic[T]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a CrudAuthorization module.
        
    Attributes:
        validation_service: ValidationService

    Provides:
        -   def execute(candidate: Any) -> InsertionDecision

    Super Class:
        CrudAuthorizationLoader
    """
    _validation_service: ValidationService
    
    def __init__(self, validation_service: ValidationService):
        super().__init__()
        self._validation_service = validation_service
        
    @property
    def validation_service(self) -> ValidationService:
        return self._validation_service

    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> InsertionDecision:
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
           InsertionDecision
        Raises:
            InsertionAuthorizationLoaderException
        """
        pass