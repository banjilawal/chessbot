# src/transit/dispatcher/authorization/computation/sequence/axial/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.sequence.axial.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar, cast

from artifcat import AxialSequenceDecision
from authorization import AxialSequencePermitter
from request import AxialSequencePermissionRequest
from transit import SequencePermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="AxialSequencePermissionRequest")

class AxialSequencePermissionDispatcher(
    SequencePermissionDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among AxialSequencePermitter instances.

    Attributes:
        permitter: AxialSequencePermitter

    Provides:
        -   def execute(candidate: Any) -> AxialSequenceDecision

    Super Class:
       SequencePermissionDispatcher
    """
    
    def __init__(self, permitter: AxialSequencePermitter[T]):
        """
        Args:
             permitter: AxialSequencePermitter[T]
        """
        super().__init__(permitter=permitter)
        
    @property
    def permitter(self) -> AxialSequencePermitter:
        return cast(AxialSequencePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> AxialSequenceDecision:
        """
        Issue a decision about a SequenceAxialSequenceRequest.
        
        Args:
            candidate: Any
        Returns:
            AxialSequenceDecision
        Raises:
            AxialSequencePermissionDispatcherException
        """
        pass