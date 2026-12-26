# src/bootstrap/authorization/computation/topology/traversal/loader.py

"""
Module: bootstrap.authorization.computation.topology.traversal.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import TraversalTopologyDecision
from bootstrap import TopologyAuthorizationLoader
from request import TraversalTopologyPermissionRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="TraversalTopologyPermissionRequest")

class TraversalTopologyAuthorizationLoader(
    TopologyAuthorizationLoader[T], ABC, Generic[T]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Run validation checks on a TraversalTopology applicant and its fields.
        
    Attributes:
        
    Provides:
        -   def execute(candidate: Any) -> TopologyDecision

    Super Class:
        TopologyAuthorizationLoader
    """
    
    def __init__(self):
        """
        Args:
        """
        super().__init__()
    

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> TraversalTopologyDecision:
        """
        Checks if the Request is the right type.

        Args:
            candidate: Any
        Returns:
           TraversalTopologyDecision
        Raises:
            TraversalTopologyAuthorizationLoaderException
        """
        pass