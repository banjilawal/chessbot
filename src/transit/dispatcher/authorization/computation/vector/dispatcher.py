# src/transit/dispatcher/authorization/computation/vectorComputation/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.vectorComputation.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import VectorComputationDecision
from authorization import VectorComputationPermitter
from request import VectorComputationPermissionRequest
from transit import ComputationPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="VectorComputationPermissionRequest")


class VectorComputationPermissionDispatcher(ComputationPermissionDispatcher[T], ABC, Generic[T]):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between VectorComputationPermitters then send the results
            back to clients.

    Attributes:
        permitter: VectorComputationPermitter[T]

    Provides:
        -   def  execute(candidate: Any) -> VectorComputationDecision

    Super Class:
       ComputationPermissionDispatcher
    """
    
    def __init__(self, permitter: VectorComputationPermitter[T]):
        """
        Args:
             permitter: VectorComputationPermitter[T]
        """
        super().__init__(permitter=permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> VectorComputationDecision:
        """
        Make a decision about a VectorComputationRequest.
        
        Args:
            candidate: Any
        Returns:
            VectorComputationDecision
        Raises:
            VectorComputationPermissionDispatcherException
        """
        pass