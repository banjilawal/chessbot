# src/authorization/permitter/computation/topology/pawn/permitter.py

"""
Module: authorization.permitter.computation.topology.pawn.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from authorization import OffsetTopologyPermitter
from request import PawnTopologyPermissionRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="PawnTopologyPermissionRequest")


class PawnTopologyPermitter(
    OffsetTopologyPermitter[T], ABC, Generic[T]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a topologyDecision about a TopologyPermissionRequest then forward
            that topologyDecision to a TopologyWorker.

    Attributes:
         loader: PawnTopologyAuthorizationLoader[T]

    Provides:
        -   def execute(candidate: Any) -> PawnTopologyDecision

    Super Class:
        OffsetTopologyPermitter
    """
    
    def __init__(
        self,
        loader: PawnTopologyAuthorizationLoader[T]
    ):
        """
        Args:
            loader: PawnTopologyAuthorizationLoader[T]
        """
        super().__init__(loader=loader)
        
        
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> PawnTopologyDecision:
        """
        Checks if a PawnTopologyPermissionRequest can be granted.

        Args:
            candidate: Any
        Returns:
           PawnTopologyDecision
        Raises:
            PawnTopologyPermitterException
        """
        pass