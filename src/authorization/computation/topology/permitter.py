# src/authorization/computation/topology/permitter.py

"""
Module: authorization.computation.topology.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import TopologyDecision
from authorization import ComputationPermitter
from bootstrap import TopologyAuthorizationLoader
from request import TopologyPermissionRequest

from util import LoggingLevelRouter

T = TypeVar("T", bound="TopologyPermissionRequest")

class TopologyPermitter(ComputationPermitter[T], ABC, Generic[T]):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Perform state and consistency checks on a VectorNodeTree computation
            applicant.

    Attributes:
        loader: TopologyAuthorizationLoader[T]

    Provides:
        -   def execute(candidate: Any) -> TopologyDecision

    Super Class:
        ComputatationPermitter
    """

    def __init__(self, loader: TopologyAuthorizationLoader[T]):
        """
        Args:
            loader: TopologyAuthorizationLoader[T]
        """
        super().__init__(loader=loader)
        
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> TopologyDecision:
        """
        Grant permission for a Computation activity.
        Args:
            candidate: Any
        Returns:
           TopologyDecision
        Raises:
            ComputationPermitterException
        """
        