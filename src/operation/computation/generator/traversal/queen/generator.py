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
        axis_sequencer: AxisProjector
        quadrant_sequencer: QuadrantProjector

     Provides:
        sequence_requests: Tuple[SequenceRequest]

     Super Class:
        TraversalRankTreeGenerator
     """
    _axis_sequencer: AxisProjector
    
    def __init__(
            self,
            root: VectorNode,
            axis_sequencer: Optional[AxisProjector] | None = None,
            quadrant_sequencer: Optional[QuadrantProjector] | None = None,
    ):
        """
        Args:
            root: VectorNode
            axis_sequencer: Optional[AxisProjector]
            quadrant_sequencer: Optional[QuadrantProjector]
        """
        super().__init__(
            root=root,
            sequencer=axis_sequencer or AxisProjector(),
        )
        self._quadrant_sequencer = quadrant_sequencer or QuadrantProjector()
        
    @property
    def axis_sequencer(self) -> AxisProjector:
        return cast(AxisProjector, super().sequencer)
    
    @property
    def quadrant_sequencer(self) -> QuadrantProjector:
        return self._quadrant_sequencer
    
    @property
    def east_sequence_request(self) -> SequenceRequestCapsule:
        return SequenceRequestCapsule(
            sequencer=self.axis_sequencer,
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
            sequencer=self.axis_sequencer,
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
            sequencer=self.axis_sequencer,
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
            sequencer=self.axis_sequencer,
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
            sequencer=self._quadrant_sequencer,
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
            sequencer=self._quadrant_sequencer,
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
            sequencer=self._quadrant_sequencer,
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
            sequencer=self._quadrant_sequencer,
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
    def sequencer(self) -> AxisProjector:
        return self.axis_sequencer