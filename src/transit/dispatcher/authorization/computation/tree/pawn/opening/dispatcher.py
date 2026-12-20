# src/transit/dispatcher/authorization/computation/tree/pawn/opening/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.tree.pawn.opening.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, Optional, TypeVar, cast

from artifcat import PawnTreeDecision
from authorization import PawnTreePermitter
from request import OpeningTreePermissionRequest
from transit import PawnTreePermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="OpeningTreePermissionRequest")

class OpeningTreePermissionDispatcher(
    PawnTreePermissionDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between PawnTreePermitters then send the results
            back to clients.

    Attributes:
        permitter: OpeningTreePermitter

    Provides:
        -   def  execute(candidate: Any) -> PawnTreeDecision

    Super Class:
       PawnTreePermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[OpeningTreePermitter] | None = None):
        """
        Args:
             permitter: Optional[OpeningTreePermitter]
        """
        super().__init__(permitter=permitter or OpeningTreePermitter())
        
    @property
    def permitter(self) -> OpeningTreePermitter:
        return cast(OpeningTreePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> PawnTreeDecision:
        """
        Make a decision about a TreePawnTreeRequest.
        
        Args:
            candidate: Any
        Returns:
            PawnTreeDecision
        Raises:
            OpeningTreePermissionDispatcherException
        """
        pass