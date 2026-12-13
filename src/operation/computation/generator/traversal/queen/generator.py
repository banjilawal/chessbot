# src/request/transaction/computation/topology/traversal/queen/request.py

"""
Module: request.transaction.computation.topology.traversal.queen.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Tuple, cast

from domain import AxisDelta, AxisTerminus, QuadrantTerminus, QuadrantStepFunction, Queen, VectorNode
from operation import AxisProjector, QuadrantProjector, SequenceTreeRequestGenerator
from request import AxisProjectionRequest, QuadrantProjectionRequest, SequenceRequestCapsule
from util import IdFactory


class QueenTreeRequestGenerator(
    SequenceTreeRequestGenerator[Queen]
):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Queen from a set of SequenceRequests
            built for each Quadrant and Axis.

     Attributes:
        root: VectorNode
        axis_step_function: AxisProjector
        quadrant_step_function: QuadrantProjector

     Provides:
        sequence_requests: Tuple[SequenceRequest]

     Super Class:
        TraversalRankTreeGenerator
     """
    _axis_step_function: AxisProjector
    
    def __init__(
            self,
            root: VectorNode,
            axis_step_function: Optional[AxisProjector] | None = None,
            quadrant_step_function: Optional[QuadrantProjector] | None = None,
    ):
        """
        Args:
            root: VectorNode
            axis_step_function: Optional[AxisProjector]
            quadrant_step_function: Optional[QuadrantProjector]
        """
        super().__init__(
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
    def east_sequence_request(self) -> SequenceRequestCapsule:
        return SequenceRequestCapsule(
            step_function=self.axis_step_function,
            terminus=AxisTerminus.EAST.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=AxisProjectionRequest(
                origin=self.root,
                delta=AxisDelta.EAST.vector,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            ),
        )

    
    @property
    def north_sequence_request(self) -> SequenceRequestCapsule:
        return SequenceRequestCapsule(
            step_function=self.axis_step_function,
            terminus=AxisTerminus.NORTH.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=AxisProjectionRequest(
                origin=self.root,
                delta=AxisDelta.NORTH.vector,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            ),
        )

    
    @property
    def west_sequence_request(self) -> SequenceRequestCapsule:
        return SequenceRequestCapsule(
            step_function=self.axis_step_function,
            terminus=AxisTerminus.WEST.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=AxisProjectionRequest(
                origin=self.root,
                delta=AxisDelta.WEST.vector,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            ),
        )

    
    @property
    def south_sequence_request(self) -> SequenceRequestCapsule:
        return SequenceRequestCapsule(
            step_function=self.axis_step_function,
            terminus=AxisTerminus.SOUTH.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=AxisProjectionRequest(
                origin=self.root,
                delta=AxisDelta.SOUTH.vector,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            ),
        )

    
    @property
    def northeast_sequence_request(self) -> SequenceRequestCapsule:
        return SequenceRequestCapsule(
            step_function=self._quadrant_step_function,
            terminus=QuadrantTerminus.NORTHEAST.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=QuadrantProjectionRequest(
                origin=self.root,
                x_step=QuadrantStepFunction.NORTHEAST.x_step,
                slope=QuadrantStepFunction.NORTHEAST.slope,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            )
        )

    
    @property
    def northwest_sequence_request(self) -> SequenceRequestCapsule:
        return SequenceRequestCapsule(
            step_function=self._quadrant_step_function,
            terminus=QuadrantTerminus.NORTHWEST.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=QuadrantProjectionRequest(
                origin=self.root,
                x_step=QuadrantStepFunction.NORTHWEST.x_step,
                slope=QuadrantStepFunction.NORTHWEST.slope,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            )
        )

    
    @property
    def southeast_sequence_request(self) -> SequenceRequestCapsule:
        return SequenceRequestCapsule(
            step_function=self._quadrant_step_function,
            terminus=QuadrantTerminus.SOUTHEAST.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=QuadrantProjectionRequest(
                origin=self.root,
                x_step=QuadrantStepFunction.SOUTHEAST.x_step,
                slope=QuadrantStepFunction.SOUTHEAST.slope,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            )
        )

    
    @property
    def southwest_sequence_request(self) -> SequenceRequestCapsule:
        return SequenceRequestCapsule(
            step_function=self._quadrant_step_function,
            terminus=QuadrantTerminus.SOUTHWEST.vector,
            projection_request=QuadrantProjectionRequest(
                origin=self.root,
                x_step=QuadrantStepFunction.SOUTHWEST.x_step,
                slope=QuadrantStepFunction.SOUTHWEST.slope,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            )
        )

    
    @property
    def sequence_requests(self) -> Tuple[SequenceRequestCapsule]:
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
    
    @property
    def step_function(self) -> AxisProjector:
        return self.axis_step_function