# src/transit/dispatcher/authorization/computation/vector/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.vector.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import VectorDecision
from authorization import VectorPermitter
from request import VectorPermissionRequest
from transit import ComputationPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="VectorPermissionRequest")


class VectorPermissionDispatcher(ComputationPermissionDispatcher[T], ABC, Generic[T]):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between VectorPermitters then send the results
            back to clients.

    Attributes:
        permitter: VectorPermitter[T]

    Provides:
        -   def  execute(candidate: Any) -> VectorDecision

    Super Class:
       ComputationPermissionDispatcher
    """
    
    def __init__(self, permitter: VectorPermitter[T]):
        """
        Args:
             permitter: VectorPermitter[T]
        """
        super().__init__(permitter=permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> VectorDecision:
        """
        Make a decision about a VectorRequest.
        
        Args:
            candidate: Any
        Returns:
            VectorDecision
        Raises:
            VectorPermissionDispatcherException
        """
        pass