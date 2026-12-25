# src/operation/computation/topology/offset/topology.py

"""
Module: operation.computation.topology.offset.topology
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, Optional, TypeVar

from artifcat import ComputationResult
from controller import VectorController
from domain import Offset
from microservice import VectorNodeInsertionMicroservice
from operation import Offset_Schema, BatchOffsetter, Topology
from production import Offset_SchemaequestBaser
from request import OffsetTopologyRequest
from transit import OffsetTopologyPermissionDispatcher
from util import LoggingLevelRouter

T = TypeVar("T", bound="OffsetTopologyRequest")

class OffsetTopology(Topology[T], ABC, Generic[T]):
    """
     Role:
         -  Topology

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest from a set of Offset_Schemaequests in a Space
            from a common VectorNode.

     Attributes:
        offset_schema: Offset

     Provides:

     Super Class:
        Topology
     """
    _offset_schema: Offset
    _offsetter: BatchOffsetter
    _compute: VectorController
    _inserter: VectorNodeInsertionMicroservice
    
    def __init__(
            self,
            offset_schema: Offset,
            permitter: OffsetTopologyPermissionDispatcher,
            offsetter: Optional[BatchOffsetter] | None = None,
            compute: Optional[VectorController] | None = None,
            inserter: Optional[VectorNodeInsertionMicroservice] | None = None,
    ):
        """
        Args:
            offset_schema: Offset
            offsetter: Optional[Offsetter]
            permitter: OffsetToprologyPermissionDispatcher
            compute: Optional[VectorController]
            inserter: Optional[VectorNodeInsertionMicroservice]
        """
        super().__init__(permitter=permitter)
        self._offset_schema = offset_schema
        self._offsetter = offsetter or BatchOffsetter()
        self._compute = compute or VectorController()
        self._inserter = inserter or VectorNodeInsertionMicroservice()
    
    @property
    def offset_schema(self) -> Offset_Schema:
        return self._offset_schema
    
    @property
    def compute(self) -> VectorController:
        return self._compute
    
    @property
    def offsetter(self) -> BatchOffsetter:
        return self._offsetter
    
    @property
    def inserter(self) -> VectorNodeInsertionMicroservice:
        return self._inserter
    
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
             OffsetopologyException
        """
        pass
    
