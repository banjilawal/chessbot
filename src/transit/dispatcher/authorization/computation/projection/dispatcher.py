# src/transit/dispatcher/authorization/computation/projection/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.projection.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import ProjectionDecision
from authorization import ProjectionPermitter
from request import ProjectionPermissionRequest
from transit import ComputationPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="ProjectionPermissionRequest")


class ProjectionPermissionDispatcher(ComputationPermissionDispatcher[T], ABC, Generic[T]):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between ProjectionPermitters then send the results
            back to clients.

    Attributes:
        permitter: ProjectionPermitter[T]

    Provides:
        -   def  execute(candidate: Any) -> ProjectionDecision

    Super Class:
       ComputationPermissionDispatcher
    """
    
    def __init__(self, permitter: ProjectionPermitter[T]):
        """
        Args:
             permitter: ProjectionPermitter[T]
        """
        super().__init__(permitter=permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ProjectionDecision:
        """
        Make a decision about a ProjectionRequest.
        
        Args:
            candidate: Any
        Returns:
            ProjectionDecision
        Raises:
            ProjectionPermissionDispatcherException
        """
        pass