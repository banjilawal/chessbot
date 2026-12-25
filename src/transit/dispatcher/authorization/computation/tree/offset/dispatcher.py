# src/transit/dispatcher/authorization/computation/tree/offset/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.tree.offset.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional

from artifcat import BatchOffsetDecision
from authorization import OffsetTreePermitter
from request import BatchOffsetPermissionRequest
from transit import TreePermissionDispatcher
from util import LoggingLevelRouter

class OffsetTreePermissionDispatcher(
    TreePermissionDispatcher[BatchOffsetPermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between OffsetTreePermitters then send the results
            back to clients.

    Attributes:
        permitter: OffsetTreePermitter

    Provides:
        -   def  execute(candidate: Any) -> OffsetTreeDecision

    Super Class:
       TreePermissionDispatcher
    """
    
    def __init__(
            self,
            permitter: Optional[OffsetTreePermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[OffsetTreePermitter]
        """
        super().__init__(permitter=permitter or OffsetTreePermitter())

    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> BatchOffsetDecision:
        """
        Make a decision about a TreeBatchOffsetRequest.
        
        Args:
            candidate: Any
        Returns:
            OffsetTreeDecision
        Raises:
            OffsetTreePermissionDispatcherException
        """
        pass