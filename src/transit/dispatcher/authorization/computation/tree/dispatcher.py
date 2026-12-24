# src/transit/dispatcher/authorization/computation/tree/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.tree.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import TreeDecision
from authorization import TreePermitter
from request import TreePermissionRequest
from transit import ComputationPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="TreePermissionRequest")


class TreePermissionDispatcher(
    ComputationPermissionDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between TreePermitters then send the results
            back to clients.

    Attributes:
        permitter: TreePermitter[T]

    Provides:
        -   def  execute(candidate: Any) -> TreeDecision

    Super Class:
       ComputationPermissionDispatcher
    """
    
    def __init__(self, permitter: TreePermitter[T]):
        """
        Args:
             permitter: TreePermitter[T]
        """
        super().__init__(permitter=permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> TreeDecision:
        """
        Make a decision about a TreeRequest.
        
        Args:
            candidate: Any
        Returns:
            TreeDecision
        Raises:
            TreePermissionDispatcherException
        """
        pass