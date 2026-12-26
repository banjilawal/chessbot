# src/bootstrap/authorization/topology/loader.py

"""
Module: bootstrap.authorization.topology.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import TopologyDecision
from bootstrap import ComputationAuthorizationLoader

from request import TopologyPermissionRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="TopologyPermissionRequest")

class TopologyAuthorizationLoader(
    ComputationAuthorizationLoader[T], ABC, Generic[T]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Run validation checks on a topology applicant and its fields.
        
    Attributes:
        
    Provides:
        -   def execute(candidate: Any) -> TopologyDecision

    Super Class:
        ComputationAuthorizationLoader
    """
    
    def __init__(self):
        """
        Args:
        """
        super().__init__()

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> TopologyDecision:
        """
        Checks if the Request is the right type.

        Args:
            candidate: Any
        Returns:
           TopologyDecision
        Raises:
            TopologyAuthorizationLoaderException
        """
        pass