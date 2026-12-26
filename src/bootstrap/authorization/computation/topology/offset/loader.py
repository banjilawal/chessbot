# src/bootstrap/authorization/computation/topology/offset/loader.py

"""
Module: bootstrap.authorization.computation.topology.offset.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import OffsetTopologyDecision
from bootstrap import TopologyAuthorizationLoader
from request import OffsetTopologyPermissionRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="OffsetTopologyPermissionRequest")

class OffsetTopologyAuthorizationLoader(
    TopologyAuthorizationLoader[T], ABC, Generic[T]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Run validation checks on an OffsetTopology applicant and its fields.
        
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
    def execute(self, candidate: Any) -> OffsetTopologyDecision:
        """
        Checks if the Request is the right type.

        Args:
            candidate: Any
        Returns:
           OffsetTopologyDecision
        Raises:
            OffsetTopologyAuthorizationLoaderException
        """
        pass