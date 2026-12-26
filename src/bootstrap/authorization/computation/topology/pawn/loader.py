# src/bootstrap/authorization/computation/topology/pawn/loader.py

"""
Module: bootstrap.authorization.computation.topology.pawn.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import PawnTopologyDecision
from bootstrap import OffsetTopologyAuthorizationLoader
from request import PawnTopologyPermissionRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="PawnTopologyPermissionRequest")

class PawnTopologyAuthorizationLoader(
    OffsetTopologyAuthorizationLoader[T], ABC, Generic[T]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Run validation checks on a PawnTopology applicant and its fields.
        
    Attributes:
        
    Provides:
        -   def execute(candidate: Any) -> PawnTopologyDecision

    Super Class:
        OffsetTopologyAuthorizationLoader
    """
    
    def __init__(self):
        """
        Args:
        """
        super().__init__()

    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> PawnTopologyDecision:
        """
        Checks if the Request is the right type.

        Args:
            candidate: Any
        Returns:
            PawnTopologyDecision
        Raises:
            PawnTopologyAuthorizationLoaderException
        """