# src/request/transaction/computation/topology/traversal/bishop/request.py

"""
Module: request.transaction.computation.topology.traversal.bishop.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Tuple, cast

from domain import Bishop, QuadrantDestination, QuadrantStepFunction, VectorNode
from operation import QuadrantProjector
from request import QuadrantProjectionRequest, SequenceRequest, TraversalTopologyRequest
from util import IdFactory


class BishopTopologyRequest(TraversalTopologyRequest[Bishop]):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provide a TreeComputer with details about a Bishop's job.

     Attributes:
        id: int
        root: VectorNode
        step_function: QuadrantProjector
        
     Provides:
        sequence_requests: Tuple[SequenceRequest]

     Super Class:
        TraversalTopologyRequest
     """
    
    def __init__(
            self,
            id: int,
            root: VectorNode,
            step_function: Optional[QuadrantProjector] | None = None,
    ):
        """
        Args:
            id: int
            root: VectorNode
            step_function: Optional[QuadrantProjector]
        """
        super().__init__(
            id=id,
            root=root,
            step_function=step_function or QuadrantProjector(),
        )
    
    @property
    def step_function(self) -> QuadrantProjector:
        return cast(QuadrantProjector, super().step_function)
        
    @property
    def northeast_sequence_request(self) -> SequenceRequest:
        request = SequenceRequest(
            step_function=self.step_function,
            terminus=QuadrantDestination.NORTHEAST.vector,
            projection_request=QuadrantProjectionRequest(
                origin=self.root,
                x_step = QuadrantStepFunction.NORTHEAST.x_step,
                slope = QuadrantStepFunction.NORTHEAST.slope,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        return request

    @property
    def northwest_sequence_request(self) -> SequenceRequest:
        request = SequenceRequest(
            step_function=self.step_function,
            terminus=QuadrantDestination.NORTHWEST.vector,
            projection_request=QuadrantProjectionRequest(
                origin=self.root,
                x_step=QuadrantStepFunction.NORTHWEST.x_step,
                slope=QuadrantStepFunction.NORTHWEST.slope,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        return request
    
    @property
    def southeast_sequence_request(self) -> SequenceRequest:
        request = SequenceRequest(
            step_function=self.step_function,
            terminus=QuadrantDestination.SOUTHEAST.vector,
            projection_request=QuadrantProjectionRequest(
                origin=self.root,
                x_step=QuadrantStepFunction.SOUTHEAST.x_step,
                slope=QuadrantStepFunction.SOUTHEAST.slope,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        return request

    @property
    def southwest_sequence_request(self) -> SequenceRequest:
        request = SequenceRequest(
            step_function=self.step_function,
            terminus=QuadrantDestination.SOUTHWEST.vector,
            projection_request=QuadrantProjectionRequest(
                origin=self.root,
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
                self.northeast_sequence_request,
                self.northwest_sequence_request,
                self.southeast_sequence_request,
                self.southwest_sequence_request,
             ]
        )
        
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, BishopTopologyRequest):
            return self.id == other.id
        return False