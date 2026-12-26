# src/transit/dispatcher/authorization/crud/deletion/remove/dispatcher.py

"""
Module: transit.dispatcher.authorization.crud.deletion.remove.dispatcher
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar, cast

from artifcat import NodeRemovalDecision
from authorization import NodeRemovalPermitter
from request import NodeRemovalPermissionRequest
from transit import DeletionPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="NodeRemovalPermissionRequest")

class NodeRemovalPermissionDispatcher(
    DeletionPermissionDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among NodeRemovalPermitter instances.

    Attributes:
        permitter: NodeRemovalPermitter[T]
        
    Provides:
        -   def execute(candidate: Any) -> NodeRemovalDecision

    Super Class:
        DeletionPermissionDispatcher
    """
    
    def __init__(self, permitter: NodeRemovalPermitter[T]):
        """
        Args:
            permitter: NodeRemovalPermitter[T]
        """
        super().__init__(permitter=permitter)

    @property
    def permitter(self) -> NodeRemovalPermitter[T]:
        return cast(NodeRemovalPermitter[T], super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> NodeRemovalDecision:
        """
        Issue a decision about a RemoveRequest.

        Args:
            candidate: Any
        Returns:
            NodeRemovalDecision
        Raises:
            NodeRemovalPermissionDispatcherException
        """
        pass
    
    
        
        
