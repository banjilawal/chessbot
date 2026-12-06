# src/request/transaction/computation/topology/traversal/queen/request.py

"""
Module: request.transaction.computation.topology.traversal.queen.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import Queen
from request import AxisSequenceRequest, QuadrantSequenceRequest, TraversalTopologyRequest


class QueenTopologyRequest(TraversalTopologyRequest[Queen]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        axis_sequence_request: AxisSequenceRequest
        quadrant_sequence_request: QuadrantSequenceRequest

     Provides:

     Super Class:
        TraversalTopologyRequest
     """
    _quadrant_sequence_request: QuadrantSequenceRequest
    
    def __init__(
            self,
            id: int,
            axis_sequence_request: AxisSequenceRequest,
            quadrant_sequence_request: QuadrantSequenceRequest,
    ):
        """
        Args:
            id: int
            axis_sequence_request: AxisSequenceRequest
            quadrant_sequence_request: QuadrantSequenceRequest
        """
        super().__init__(
            id=id,
            sequence_request=axis_sequence_request,
        )
        self._quadrant_sequence_request = quadrant_sequence_request
    
    @property
    def axis_sequence_request(self) -> AxisSequenceRequest:
        return cast(AxisSequenceRequest, super().sequence_request)
    
    @property
    def quadrant_sequence_request(self) -> QuadrantSequenceRequest:
        return self._quadrant_sequence_request
    
    @property
    def sequence_request(self) -> AxisSequenceRequest:
        return self.axis_sequence_request
    
    # @property
    # def east_request(self) -> EastAxisSequenceRequest:
    #     return EastAxisSequenceRequest(
    #         node=self.origin,
    #         id=IdFactory.next_id(class_name="Request"),
    #     )
    #
    # @property
    # def north_request(self) -> NorthAxisSequenceRequest:
    #     return NorthAxisSequenceRequest(
    #         node=self.origin,
    #         id=IdFactory.next_id(class_name="Request"),
    #     )
    #
    # @property
    # def south_request(self) -> SouthAxisSequenceRequest:
    #     return SouthAxisSequenceRequest(
    #         node=self.origin,
    #         id=IdFactory.next_id(class_name="Request"),
    #     )
    #
    # @property
    # def west_request(self) -> WestAxisSequenceRequest:
    #     return WestAxisSequenceRequest(
    #         node=self.origin,
    #         id=IdFactory.next_id(class_name="Request"),
    #     )
    #
    # @property
    # def northeast_request(self) -> NortheastQuadrantSequenceRequest:
    #     return NortheastQuadrantSequenceRequest(
    #         node=self.origin,
    #         id=IdFactory.next_id(class_name="Request"),
    #     )
    #
    # @property
    # def northwest_request(self) -> NorthwestQuadrantSequenceRequest:
    #     return NorthwestQuadrantSequenceRequest(
    #         node=self.origin,
    #         id=IdFactory.next_id(class_name="Request"),
    #     )
    #
    # @property
    # def southeast_request(self) -> SoutheastQuadrantSequenceRequest:
    #     return SoutheastQuadrantSequenceRequest(
    #         node=self.origin,
    #         id=IdFactory.next_id(class_name="Request"),
    #     )
    #
    # @property
    # def southwest_request(self) -> SouthwestQuadrantSequenceRequest:
    #     return SouthwestQuadrantSequenceRequest(
    #         node=self.origin,
    #         id=IdFactory.next_id(class_name="Request"),
    #     )
    #
    # @property
    # def quadrant_sequence_requests(self) -> List:
    #     return [
    #         self.east_request,
    #         self.north_request,
    #         self.south_request,
    #         self.west_request,
    #         self.northeast_request,
    #         self.northwest_request,
    #         self.southeast_request,
    #         self.southwest_request,
    #     ]
        
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, QueenTopologyRequest):
            return self.id == other.id
        return False