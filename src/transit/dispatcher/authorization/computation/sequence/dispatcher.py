# src/transit/dispatcher/authorization/computation/sequence/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.sequence.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import SequenceDecision
from authorization import SequencePermitter
from request import SequencePermissionRequest
from transit import ComputationPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="SequencePermissionRequest")


class SequencePermissionDispatcher(
    ComputationPermissionDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between SequencePermitters then send the results
            back to clients.

    Attributes:
        permitter: SequencePermitter[T]

    Provides:
        -   def  execute(candidate: Any) -> SequenceDecision

    Super Class:
       ComputationPermissionDispatcher
    """
    
    def __init__(self, permitter: SequencePermitter[T]):
        """
        Args:
             permitter: SequencePermitter[T]
        """
        super().__init__(permitter=permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> SequenceDecision:
        """
        Make a decision about a SequenceRequest.
        
        Args:
            candidate: Any
        Returns:
            SequenceDecision
        Raises:
            SequencePermissionDispatcherException
        """
        pass