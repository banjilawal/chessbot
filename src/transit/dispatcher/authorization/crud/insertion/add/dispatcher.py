# src/transit/dispatcher/authorization/crud/insertion/add/dispatcher.py

"""
Module: transit.dispatcher.authorization.crud.insertion.add.dispatcher
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar, cast

from artifcat import NodeAppendDecision
from authorization import NodeAppendPermitter
from request import NodeAppendPermissionRequest
from transit import InsertionPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="NodeAppendPermissionRequest")

class NodeAppendPermissionDispatcher(
    InsertionPermissionDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among NodeAppendPermitter instances.

    Attributes:
        permitter: NodeAppendPermitter[T]
        
    Provides:
        -   def execute(candidate: Any) -> NodeAppendDecision

    Super Class:
        InsertionPermissionDispatcher
    """
    
    def __init__(self, permitter: NodeAppendPermitter[T]):
        """
        Args:
            permitter: NodeAppendPermitter[T]
        """
        super().__init__(permitter=permitter)

    @property
    def permitter(self) -> NodeAppendPermitter[T]:
        return cast(NodeAppendPermitter[T], super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> NodeAppendDecision:
        """
        Issue a decision about a AddRequest.

        Args:
            candidate: Any
        Returns:
            NodeAppendDecision
        Raises:
            AddNodePermissionDispatcherException
        """
        pass
    
    
        
        
