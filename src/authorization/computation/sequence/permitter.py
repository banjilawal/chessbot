# src/authorization/computation/sequence/sequence.py

"""
Module: authorization.computation.sequeunce.sequence
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from artifcat import SequenceDecision
from authorization import ComputationPermitter
from bootstrap import SequenceAuthorizationLoader
from request import SequencePermissionRequest

from util import LoggingLevelRouter

T = TypeVar("T", bound="SequencePermissionRequest")

class SequencePermitter(ComputationPermitter[T], ABC, Generic[T]):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Perform state and consistency checks on a VectorNodeChain computation
            applicant.

    Attributes:
        loader: SequenceAuthorizationLoader[T]

    Provides:
        -   def execute(candidate: Any) -> SequenceDecision

    Super Class:
        ComputatationPermitter
    """

    def __init__(self, loader: SequenceAuthorizationLoader[T]):
        """
        Args:
            loader: SequenceAuthorizationLoader[T]
        """
        super().__init__(loader=loader)
        
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> SequenceDecision:
        """
        Grant permission for a Computation activity.
        Args:
            candidate: Any
        Returns:
           SequenceDecision
        Raises:
            ComputationPermitterException
        """
        