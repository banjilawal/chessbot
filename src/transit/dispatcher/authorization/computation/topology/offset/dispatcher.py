# src/transit/dispatcher/authorization/computation/topology/offset/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.offset.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional

from artifcat import OffsetTopologyDecision
from authorization import OffsetTopologyPermitter
from request import OffsetTopologyPermissionRequest
from transit import TopologyPermissionDispatcher
from util import LoggingLevelRouter

class OffsetTopologyPermissionDispatcher(
    TopologyPermissionDispatcher[OffsetTopologyPermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between OffsetTopologyPermitters then send the results
            back to clients.

    Attributes:
        permitter: OffsetTopologyPermitter

    Provides:
        -   def  execute(candidate: Any) -> OffsetTopologyDecision

    Super Class:
       TopologyPermissionDispatcher
    """
    
    def __init__(
            self,
            permitter: Optional[OffsetTopologyPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[OffsetTopologyPermitter]
        """
        super().__init__(permitter=permitter or OffsetTopologyPermitter())

    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> OffsetTopologyDecision:
        """
        Make a decision about a TopologyOffsetTopologyRequest.
        
        Args:
            candidate: Any
        Returns:
            OffsetTopologyDecision
        Raises:
            OffsetTopologyPermissionDispatcherException
        """
        pass