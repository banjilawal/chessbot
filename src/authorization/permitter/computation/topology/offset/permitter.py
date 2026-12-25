# src/authorization/permitter/computation/topology/offset/permitter.py

"""
Module: authorization.permitter.computation.topology.offset.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar, cast

from artifcat import OffsetTopologyDecision
from authorization import TopologyPermitter

from bootstrap import OffsetTopologyAuthorizationLoader
from request import OffsetTopologyPermissionRequest, OffsetTopologyRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="OffsetTopologyPermissionRequest")

class OffsetTopologyPermitter(
    TopologyPermitter[T], ABC, Generic[T]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a topologyDecision about a TopologyPermissionRequest then forward
            that topologyDecision to a TopologyWorker.

    Attributes:
        loader: OffsetTopologyAuthorizationLoader[T]

    Provides:
        -   def execute(candidate: Any) -> OffsetTopologyDecision

    Super Class:
        TopologyPermitter
    """
    
    def __init__(self, loader: OffsetTopologyAuthorizationLoader[T]):
        """
        Args:
            loader: Optional[OffsetTopologyAuthorizationLoader]
        """
        super().__init__(loader=loader)
    
    @property
    def loader(self) -> OffsetTopologyAuthorizationLoader:
        return cast(OffsetTopologyAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> OffsetTopologyDecision:
        """
        Checks if a OffsetTopologyPermissionRequest can be granted.
        
        Args:
            candidate: Any
        Returns:
           OffsetTopologyDecision
        Raises:
            OffsetTopologyPermitterException
        """
        pass
        