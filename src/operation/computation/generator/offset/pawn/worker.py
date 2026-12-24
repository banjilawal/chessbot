# src/operation/computation/generator/offset/pawn/generator.py

"""
Module: operation.computation.generator.offset.pawn.generator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from artifcat import ComputationResult
from domain import Offset
from operation import OffsetTopology
from request import PawnTopologyRequest
from transit import PawnTopologyPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="PawnTopologyRequest")

class PawnTopology(OffsetTopology[T], ABC, Generic[T]):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest from a set of Offset_Schemaequests in a Space
            from a common VectorNode.

     Attributes:
        offset_schema: Offset

     Provides:

     Super Class:
        OffsetTopology
     """
    
    def __init__(
            self,
            offset_schema: Offset,
            permitter: PawnTopologyPermissionDispatcher,
    ):
        """
        Args:
            offset_schema: Offset
            permitter: OffsetToprologyPermissionDispatcher
        """
        super().__init__(permitter=permitter, offset_schema=offset_schema)
    
    @abstractmethod
    @LoggingLevelRouter.monitor
    def execute(self, request: T) -> ComputationResult:
        """
        Get the next Vector using addition.

        Args:
            request: T
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
             PawnTopologyException
        """
        pass
    
