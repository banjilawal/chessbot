# src/transit/dispatcher/authorization/computation/topology/traversal/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.traversal.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import TraversalTopologyDecision
from authorization import TraversalTopologyPermitter
from request import TraversalTopologyPermissionRequest
from transit import TopologyPermissionDispatcher
from util import LoggingLevelRouter


T = TypeVar("T", bound="TraversalTopologyPermissionRequest")

class TraversalTopologyPermissionDispatcher(
    TopologyPermissionDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among TraversalTopologyPermitter instances.

    Attributes:
        permitter: TraversalTopologyPermitter[T]

    Provides:
        -   def execute(candidate: Any) -> TraversalTopologyDecision

    Super Class:
       TopologyPermissionDispatcher
    """
    
    def __init__(self, permitter: TraversalTopologyPermitter[T]):
        """
        Args:
             permitter: TopologyPermitter[T]
        """
        super().__init__(permitter=permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> TraversalTopologyDecision:
        """
        Issue a decision about a TraversalTopologyRequest.

        Args:
            candidate: Any
        Returns:
            TraversalTopologyDecision
        Raises:
            TraversalTopologyPermissionDispatcherException
        """
        pass