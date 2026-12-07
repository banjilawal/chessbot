# src/request/transaction/computation/topology/traversal/rook/request.py

"""
Module: request.transaction.computation.topology.traversal.rook.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Tuple, cast

from domain import AxisDelta, AxisDestination, Rook, VectorNode
from operation import AxisProjector
from request import AxisProjectionRequest, SequenceRequest, TraversalTopologyRequest
from util import IdFactory


class RookTopologyRequest(TraversalTopologyRequest[Rook]):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provide a TreeComputer with details about a Rook's job.

     Attributes:
        id: int
        root: VectorNode
        step_function: AxisProjector

     Provides:
        sequence_requests: Tuple[SequenceRequest]

     Super Class:
        TraversalTopologyRequest
     """
    
    def __init__(
            self,
            id: int,
            root: VectorNode,
            step_function: Optional[AxisProjector] | None = None,
    ):
        """
        Args:
            id: int
            root: VectorNode
            step_function: Optional[AxisProjector]
        """
        super().__init__(
            id=id,
            root=root,
            step_function=step_function or AxisProjector(),
        )
    
    @property
    def step_function(self) -> AxisProjector:
        return cast(AxisProjector, super().step_function)
        
    @property
    def east_sequence_request(self) -> SequenceRequest:
        request = SequenceRequest(
            step_function=AxisProjector(),
            terminus=AxisDestination.EAST.vector,
            id=IdFactory.next_id(class_name="Request"),
            projection_request=AxisProjectionRequest(
                origin=self.root,
                delta=AxisDelta.EAST.vector,
                id=IdFactory.next_id(class_name="Request")
            ),
        )
        return request
    
    @property
    def north_sequence_request(self) -> SequenceRequest:
        request = SequenceRequest(
            step_function=AxisProjector(),
            terminus=AxisDestination.NORTH.vector,
            id=IdFactory.next_id(class_name="Request"),
            projection_request=AxisProjectionRequest(
                origin=self.root,
                delta=AxisDelta.NORTH.vector,
                id=IdFactory.next_id(class_name="Request")
            ),
        )
        return request
    
    @property
    def west_sequence_request(self) -> SequenceRequest:
        request = SequenceRequest(
            step_function=AxisProjector(),
            terminus=AxisDestination.WEST.vector,
            id=IdFactory.next_id(class_name="Request"),
            projection_request=AxisProjectionRequest(
                origin=self.root,
                delta=AxisDelta.WEST.vector,
                id=IdFactory.next_id(class_name="Request")
            ),
        )
        return request
    
    @property
    def south_sequence_request(self) -> SequenceRequest:
        request = SequenceRequest(
            step_function=AxisProjector(),
            terminus=AxisDestination.SOUTH.vector,
            id=IdFactory.next_id(class_name="Request"),
            projection_request=AxisProjectionRequest(
                origin=self.root,
                delta=AxisDelta.SOUTH.vector,
                id=IdFactory.next_id(class_name="Request")
            ),
        )
        return request
        
    @property 
    def sequence_requests(self) -> Tuple[SequenceRequest]:
        return Tuple(
            [
                self.east_sequence_request,
                self.north_sequence_request,
                self.west_sequence_request,
                self.south_sequence_request,
            ]
        )

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, RookTopologyRequest):
            return self.id == other.id
        return False