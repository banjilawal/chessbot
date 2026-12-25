# src/authorization/permitter/computation/topology/traversal/permitter.py

"""
Module: authorization.permitter.computation.topology.traversal.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar, cast

from artifcat import TraversalTopologyDecision
from authorization import TopologyPermitter

from bootstrap import TraversalTopologyAuthorizationLoader
from request import TraversalTopologyPermissionRequest, TraversalTopologyRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="TraversalTopologyPermissionRequest")

class TraversalTopologyPermitter(
    TopologyPermitter[T], ABC, Generic[T]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a topologyDecision about a TopologyPermissionRequest then forward
            that topologyDecision to a TopologyWorker.

    Attributes:
        loader: TraversalTopologyAuthorizationLoader[T]

    Provides:
        -   def execute(candidate: Any) -> TraversalTopologyDecision

    Super Class:
        TopologyPermitter
    """
    
    def __init__(self, loader: TraversalTopologyAuthorizationLoader[T]):
        """
        Args:
            loader: Optional[TraversalTopologyAuthorizationLoader]
        """
        super().__init__(loader=loader)
    
    @property
    def loader(self) -> TraversalTopologyAuthorizationLoader:
        return cast(TraversalTopologyAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> TraversalTopologyDecision:
        """
        Checks if a TraversalTopologyPermissionRequest can be granted.
        
        Args:
            candidate: Any
        Returns:
           TraversalTopologyDecision
        Raises:
            TraversalTopologyPermitterException
        """
        pass
        