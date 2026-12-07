# src/request/transaction/computation/topology/traversal/queen/request.py

"""
Module: request.transaction.computation.topology.traversal.queen.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Tuple, cast

from domain import AxisDelta, AxisDestination, QuadrantDestination, QuadrantStepFunction, Queen, VectorNode
from operation import AxisProjector, QuadrantProjector
from request import (
    AxisProjectionRequest, AxisSequenceRequest, QuadrantProjectionRequest, QuadrantSequenceRequest, SequenceRequest,
    TraversalTopologyRequest
)
from util import IdFactory


class QueenTopologyRequest(TraversalTopologyRequest[Queen]):
    """
      Role:
          -  Messaging

      Responsibilities:
         1.  Provide a TreeComputer with details about a Quuen's job.

      Attributes:
        id: int
        root: VectorNode
        axis_step_function: Optional[AxisProjector]
        quadrant_step_function: Optional[QuadrantProjector]

      Provides:
        sequence_requests: Tuple[SequenceRequest]
        
      Super Class:
         TraversalTopologyRequest
      """
    _axis_step_function: AxisProjector
    
    def __init__(
            self,
            id: int,
            root: VectorNode,
            axis_step_function: Optional[AxisProjector] | None = None,
            quadrant_step_function: Optional[QuadrantProjector] | None = None,
    ):
        """
        Args:
            id: int
            root: VectorNode
            axis_step_function: Optional[AxisProjector]
            quadrant_step_function: Optional[QuadrantProjector]
        """
        super().__init__(
            id=id,
            root=root,
            step_function=axis_step_function or AxisProjector(),
        )
        self._quadrant_step_function = quadrant_step_function or QuadrantProjector()
        
    @property
    def axis_step_function(self) -> AxisProjector:
        return cast(AxisProjector, super().step_function)
    
    @property
    def quadrant_step_function(self) -> QuadrantProjector:
        return self._quadrant_step_function
    
    @property
    def east_sequence_request(self) -> SequenceRequest:
        request = SequenceRequest(
            step_function=self.axis_step_function,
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
            step_function=self.axis_step_function,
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
            step_function=self.axis_step_function,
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
            step_function=self.axis_step_function,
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
    def northeast_sequence_request(self) -> SequenceRequest:
        request = SequenceRequest(
            step_function=self._quadrant_step_function,
            terminus=QuadrantDestination.NORTHEAST.vector,
            projection_request=QuadrantProjectionRequest(
                origin=self.root,
                x_step=QuadrantStepFunction.NORTHEAST.x_step,
                slope=QuadrantStepFunction.NORTHEAST.slope,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        return request
    
    @property
    def northwest_sequence_request(self) -> SequenceRequest:
        request = SequenceRequest(
            step_function=self._quadrant_step_function,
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
            step_function=self._quadrant_step_function,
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
            step_function=self._quadrant_step_function,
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
                self.east_sequence_request,
                self.north_sequence_request,
                self.west_sequence_request,
                self.south_sequence_request,
                self.northeast_sequence_request,
                self.northwest_sequence_request,
                self.southeast_sequence_request,
                self.southwest_sequence_request,
            ]
        )
        
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, QueenTopologyRequest):
            return self.id == other.id
        return False
    
    @property
    def step_function(self) -> AxisProjector:
        return self.axis_step_function