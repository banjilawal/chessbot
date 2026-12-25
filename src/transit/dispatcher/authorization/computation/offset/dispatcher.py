# src/transit/dispatcher/authorization/computation/offset/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.offset.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional

from artifcat import BatchOffsetDecision
from authorization import BatchOffsetPermitter
from request import BatchOffsetPermissionRequest
from transit import TreePermissionDispatcher
from util import LoggingLevelRouter

class BatchOffsetPermissionDispatcher(
    TreePermissionDispatcher[
        BatchOffsetPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among BatchOffsetPermitter instances.

    Attributes:
        permitter: BatchOffsetPermitter

    Provides:
        -   def  execute(candidate: Any) -> BatchOffsetDecision

    Super Class:
       TreePermissionDispatcher
    """
    
    def __init__(
            self,
            permitter: Optional[BatchOffsetPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[BatchOffsetPermitter]
        """
        super().__init__(permitter=permitter or BatchOffsetPermitter())

    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> BatchOffsetDecision:
        """
        Make a decision about a TreeBatchOffsetRequest.
        
        Args:
            candidate: Any
        Returns:
            BatchOffsetDecision
        Raises:
            BatchOffsetPermissionDispatcherException
        """
        pass