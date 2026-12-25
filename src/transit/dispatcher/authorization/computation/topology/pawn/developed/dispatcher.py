# src/transit/dispatcher/authorization/computation/topology/pawn/developed/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.pawn.developed.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, Optional, TypeVar, cast

from artifcat import DevelopedTopologyDecision, PawnTopologyDecision
from authorization import PawnTopologyPermitter
from request import DevelopedTopologyPermissionRequest
from transit import PawnTopologyPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="DevelopedTopologyPermissionRequest")

class DevelopedTopologyPermissionDispatcher(
    PawnTopologyPermissionDispatcher[T], Generic[T]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between PawnTopologyPermitters then send the results
            back to clients.

    Attributes:
        permitter: DevelopedTopologyPermitter

    Provides:
        -   def  execute(candidate: Any) -> PawnTopologyDecision

    Super Class:
       PawnTopologyPermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[DevelopedTopologyPermitter] | None = None):
        """
        Args:
             permitter: Optional[DevelopedTopologyPermitter]
        """
        super().__init__(permitter=permitter or DevelopedTopologyPermitter())
        
    @property
    def permitter(self) -> DevelopedTopologyPermitter:
        return cast(DevelopedTopologyPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> DevelopedTopologyDecision:
        """
        Make a decision about a TopologyPawnTopologyRequest.
        
        Args:
            candidate: Any
        Returns:
            PawnTopologyDecision
        Raises:
            DevelopedTopologyPermissionDispatcherException
        """
        pass