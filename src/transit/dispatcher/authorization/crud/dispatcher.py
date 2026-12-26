# src/transit/dispatcher/authorization/crud/dispatcher.py

"""
Module: transit.dispatcher.authorization.crud.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar, cast

from artifcat import CrudDecision
from authorization import CrudPermitter
from request import CrudPermissionRequest
from transit import PermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="CrudPermissionRequest")


class CrudPermissionDispatcher(
    PermissionDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among CrudPermitter instances.

    Attributes:
        permitter: CrudPermitter[T]

    Provides:
        -   def execute(candidate: Any) -> CrudDecision

    Super Class:
        PermissionDispatcher
    """
    
    def __init__(self, permitter: CrudPermitter[T]):
        """
        Args:
             permitter: CrudPermitter[T]
        """
        super().__init__(permitter=permitter)
    
    @property
    def permitter(self) -> CrudPermitter:
        return cast(CrudPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> CrudDecision:
        """
        Issue a decision about a CrudRequest.

        Args:
            candidate: Any
        Returns:
            CrudDecision
        Raises:
            CrudPermissionDispatcherException
        """
        pass