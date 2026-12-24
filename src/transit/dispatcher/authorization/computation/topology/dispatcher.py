# src/transit/dispatcher/authorization/computation/topology/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import TopologyDecision
from authorization import TopologyPermitter
from request import TopologyPermissionRequest
from transit import ComputationPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="TopologyPermissionRequest")


class TopologyPermissionDispatcher(
    ComputationPermissionDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between TopologyPermitters then send the results
            back to clients.

    Attributes:
        permitter: TopologyPermitter[T]

    Provides:
        -   def  execute(candidate: Any) -> TopologyDecision

    Super Class:
       ComputationPermissionDispatcher
    """
    
    def __init__(self, permitter: TopologyPermitter[T]):
        """
        Args:
             permitter: TopologyPermitter[T]
        """
        super().__init__(permitter=permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> TopologyDecision:
        """
        Make a decision about a TopologyRequest.
        
        Args:
            candidate: Any
        Returns:
            TopologyDecision
        Raises:
            TopologyPermissionDispatcherException
        """
        pass