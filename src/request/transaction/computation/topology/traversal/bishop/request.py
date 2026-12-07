# src/request/transaction/computation/topology/traversal/bishop/request.py

"""
Module: request.transaction.computation.topology.traversal.bishop.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import List, Tuple, cast

from domain import Bishop, QuadrantDestination, QuadrantStepFunction, VectorNode
from operation import QuadrantProjector
from request import QuadrantProjectionRequest, QuadrantSequenceRequest, SequenceRequest, TraversalTopologyRequest
from util import IdFactory


class BishopTopologyRequest(TraversalTopologyRequest[Bishop]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        sequence_request: QuadrantSequenceRequest
        
     Provides:

     Super Class:
        TraversalTopologyRequest
     """
    _root: VectorNode
    
    def __init__(
            self,
            id: int,
            root: VectorNode,
            sequence_request: QuadrantSequenceRequest):
        """
        Args:
            id: int
            root: VectorNode
            sequence_request: QuadrantSequenceRequest
        """
        super().__init__(id=id, sequence_request=sequence_request)
        self._root = root
        
    @property
    def sequence_request(self) -> QuadrantSequenceRequest:
        return cast(QuadrantSequenceRequest, super().sequence_request)
        
    @property
    def northeast_request(self) -> SequenceRequest:
        request = SequenceRequest(
            terminus=QuadrantDestination.NORTHEAST.vector,
            projection_request=QuadrantProjectionRequest(
                origin=self._root,
                x_step = QuadrantStepFunction.NORTHEAST.x_step,
                slope = QuadrantStepFunction.NORTHEAST.slope,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        return request

    @property
    def northwest_request(self) -> SequenceRequest:
        request = SequenceRequest(
            terminus=QuadrantDestination.NORTHWEST.vector,
            projection_request=QuadrantProjectionRequest(
                origin=self._root,
                x_step=QuadrantStepFunction.NORTHWEST.x_step,
                slope=QuadrantStepFunction.NORTHWEST.slope,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        return request
    
    @property
    def southeast_request(self) -> SequenceRequest:
        request = SequenceRequest(
            terminus=QuadrantDestination.SOUTHEAST.vector,
            projection_request=QuadrantProjectionRequest(
                origin=self._root,
                x_step=QuadrantStepFunction.SOUTHEAST.x_step,
                slope=QuadrantStepFunction.SOUTHEAST.slope,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        return request

    @property
    def southwest_request(self) -> SequenceRequest:
        request = SequenceRequest(
            terminus=QuadrantDestination.SOUTHWEST.vector,
            projection_request=QuadrantProjectionRequest(
                origin=self._root,
                x_step=QuadrantStepFunction.SOUTHWEST.x_step,
                slope=QuadrantStepFunction.SOUTHWEST.slope,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        return request

    @property
    def sequence_requests(self) -> Tuple[SequenceRequest]:
        return Tuple(
            [
                self.northeast_request,
                self.northwest_request,
                self.southeast_request,
                self.southwest_request,
             ]
        )
        
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, BishopTopologyRequest):
            return self.id == other.id
        return False