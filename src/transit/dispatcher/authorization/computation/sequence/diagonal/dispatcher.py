# src/transit/dispatcher/authorization/computation/sequence/diagonal/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.sequence.diagonal.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar

from artifcat import DiagonalSequenceDecision
from authorization import DiagonalSequencePermitter
from request import DiagonalSequencePermissionRequest
from transit import SequencePermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="DiagonalSequencePermissionRequest")

class DiagonalSequencePermissionDispatcher(
    SequencePermissionDispatcher[T], ABC, Generic[T]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between DiagonalSequencePermitters then send the results
            back to clients.

    Attributes:
        permitter: DiagonalSequencePermitter

    Provides:
        -   def  execute(candidate: Any) -> DiagonalSequenceDecision

    Super Class:
       SequencePermissionDispatcher
    """
    
    def __init__(self, permitter: DiagonalSequencePermitter[T]):
        """
        Args:
             permitter: DiagonalSequencePermitter[T]
        """
        super().__init__(permitter=permitter)
        
    @property
    def permitter(self) -> DiagonalSequencePermitter:
        return cast(DiagonalSequencePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> DiagonalSequenceDecision:
        """
        Make a decision about a SequenceDiagonalSequenceRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the SequenceDiagonalSequenceRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            DiagonalSequenceDecision
        Raises:
            DiagonalSequencePermissionDispatcherException
        """
        pass