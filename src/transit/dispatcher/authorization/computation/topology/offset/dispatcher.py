# src/transit/dispatcher/authorization/computation/topology/offset/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.offset.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import OffsetTopologyDecision
from authorization import OffsetTopologyPermitter
from request import OffsetTopologyPermissionRequest
from transit import TopologyPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="OffsetTopologyPermissionRequest")

class OffsetTopologyPermissionDispatcher(
    TopologyPermissionDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among OffsetTopologyPermitter instances.

    Attributes:
        permitter: OffsetTopologyPermitter

    Provides:
        -   def execute(candidate: Any) -> OffsetTopologyDecision

    Super Class:
       TopologyPermissionDispatcher
    """
    
    def __init__(self, permitter: OffsetTopologyPermitter):
        """
        Args:
             permitter: OffsetTopologyPermitter
        """
        super().__init__(permitter=permitter)

    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> OffsetTopologyDecision:
        """
        Issue a decision about a TopologyOffsetTopologyRequest.
        
        Args:
            candidate: Any
        Returns:
            OffsetTopologyDecision
        Raises:
            OffsetTopologyPermissionDispatcherException
        """
        pass