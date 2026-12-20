# src/transit/dispatcher/authorization/computation/tree/pawn/developed/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.tree.pawn.developed.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, Optional, TypeVar, cast

from artifcat import PawnTreeDecision
from authorization import PawnTreePermitter
from request import DevelopedTreePermissionRequest
from transit import PawnTreePermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="DevelopedTreePermissionRequest")

class DevelopedTreePermissionDispatcher(
    PawnTreePermissionDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between PawnTreePermitters then send the results
            back to clients.

    Attributes:
        permitter: DevelopedTreePermitter

    Provides:
        -   def  execute(candidate: Any) -> PawnTreeDecision

    Super Class:
       PawnTreePermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[DevelopedTreePermitter] | None = None):
        """
        Args:
             permitter: Optional[DevelopedTreePermitter]
        """
        super().__init__(permitter=permitter or DevelopedTreePermitter())
        
    @property
    def permitter(self) -> DevelopedTreePermitter:
        return cast(DevelopedTreePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> PawnTreeDecision:
        """
        Make a decision about a TreePawnTreeRequest.
        
        Args:
            candidate: Any
        Returns:
            PawnTreeDecision
        Raises:
            DevelopedTreePermissionDispatcherException
        """
        pass