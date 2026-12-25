# src/transit/dispatcher/authorization/computation/topology/pawn/opening/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.pawn.opening.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations


from typing import Any, Generic, Optional, TypeVar, cast

from artifcat import OpeningTopologyDecision, PawnTopologyDecision
from authorization import PawnTopologyPermitter
from request import OpeningTopologyPermissionRequest
from transit import PawnTopologyPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="OpeningTopologyPermissionRequest")

class OpeningTopologyPermissionDispatcher(
    PawnTopologyPermissionDispatcher[T], Generic[T]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between PawnTopologyPermitters then send the results
            back to clients.

    Attributes:
        permitter: OpeningTopologyPermitter

    Provides:
        -   def  execute(candidate: Any) -> PawnTopologyDecision

    Super Class:
       PawnTopologyPermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[OpeningTopologyPermitter] | None = None):
        """
        Args:
             permitter: Optional[OpeningTopologyPermitter]
        """
        super().__init__(permitter=permitter or OpeningTopologyPermitter())
        
    @property
    def permitter(self) -> OpeningTopologyPermitter:
        return cast(OpeningTopologyPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> OpeningTopologyDecision:
        """
        Make a decision about a TopologyPawnTopologyRequest.
        
        Args:
            candidate: Any
        Returns:
            PawnTopologyDecision
        Raises:
            OpeningTopologyPermissionDispatcherException
        """
        pass