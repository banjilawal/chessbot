# src/authorization/permitter/computation/projection/permitter.py

"""
Module: authorization.permitter.computation.projection.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import ProjectionDecision
from authorization import ComputationPermitter, Permitter
from bootstrap import ProjectionAuthorizationLoader
from request import ProjectionPermissionRequest

from util import LoggingLevelRouter

T = TypeVar("T", bound="ProjectionPermissionRequest")

class ProjectionComputationPermitter(ComputationPermitter[T], ABC, Generic[T]):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a decision about a ComputationPermissionRequest.

    Attributes:
        loader: ComputationAuthorizationLoader[T]

    Provides:
        -   def execute(candidate: Any) -> ProjectionDecision

    Super Class:
        ComputationPermitter
    """

    def __init__(self, loader: ProjectionAuthorizationLoader[T]):
        """
        Args:
            loader: ProjectionAuthorizationLoader[T]
        """
        super().__init__(loader=loader)
        
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ProjectionDecision:
        """
        Grant permission for a Computation activity.
        Args:
            candidate: Any
        Returns:
           ProjectionDecision
        Raises:
            ProjectionComputationPermitter
        """
        