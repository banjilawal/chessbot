# src/transit/dispatcher/authorization/computation/tree/traversal/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.tree.traversal.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import TraversalTreeDecision
from authorization import TraversalTreePermitter
from request import TraversalTreePermissionRequest
from transit import TreePermissionDispatcher
from util import LoggingLevelRouter


T = TypeVar("T", bound="TraversalTreePermissionRequest")

class TraversalTreePermissionDispatcher(
    TreePermissionDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between TraversalTreePermitters then send the results
            back to clients.

    Attributes:
        permitter: TraversalTreePermitter

    Provides:
        -   def  execute(candidate: Any) -> TraversalTreeDecision

    Super Class:
       TreePermissionDispatcher
    """
    
    def __init__(self, permitter: TraversalTreePermitter[T]):
        """
        Args:
             permitter: Optional[TraversalTreePermitter]
        """
        super().__init__(permitter=permitter)

    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> TraversalTreeDecision:
        """
        Make a decision about a TreeTraversalTreeRequest.
        
        Args:
            candidate: Any
        Returns:
            TraversalTreeDecision
        Raises:
            TraversalTreePermissionDispatcherException
        """
        pass