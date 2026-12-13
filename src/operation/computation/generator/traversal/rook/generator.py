# src/operation/computation/generator/traversal/rook/generator/traversal.py

"""
Module: operation.computation.generator.traversal.rook.generator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Tuple, cast

from domain import AxisDelta, Rook, AxisTerminus, VectorNode
from operation import AxisProjector, SequenceTreeRequestGenerator
from request import AxisProjectionRequest, SequenceRequestCapsule
from util import IdFactory


class RookTreeRequestGenerator(
    SequenceTreeRequestGenerator[Rook]
):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Rook from a set of SequenceRequests
            built for each Axis.

     Attributes:
        root: VectorNode
        step_function: AxisProjector

     Provides:
        sequence_requests: Tuple[SequenceRequest]

     Super Class:
        TraversalRankTreeGenerator
     """
    
    def __init__(
            self,
            root: VectorNode,
            step_function: Optional[AxisProjector] | None = None,
    ):
        """
        Args:
            root: VectorNode
            step_function: Optional[AxisProjector]
        """
        super().__init__(
            root=root,
            step_function=step_function or AxisProjector(),
        )
    
    @property
    def step_function(self) -> AxisProjector:
        return cast(AxisProjector, super().step_function)
        
    @property
    def east_sequence_request(self) -> SequenceRequestCapsule:
        return SequenceRequestCapsule(
            step_function=AxisProjector(),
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
            step_function=AxisProjector(),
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
            step_function=AxisProjector(),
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
            step_function=AxisProjector(),
            terminus=AxisTerminus.SOUTH.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=AxisProjectionRequest(
                origin=self.root,
                delta=AxisDelta.SOUTH.vector,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            ),
        )

        
    @property 
    def sequence_requests(self) -> Tuple[SequenceRequestCapsule]:
        return Tuple(
            [
                self.east_sequence_request,
                self.north_sequence_request,
                self.west_sequence_request,
                self.south_sequence_request,
            ]
        )