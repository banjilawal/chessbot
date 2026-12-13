# src/operation/computation/generator/traversal/bishop/generator/traversal.py

"""
Module: operation.computation.generator.traversal.bishop.generator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Tuple, cast

from domain import Bishop, QuadrantTerminus, QuadrantStepFunction, VectorNode
from operation import QuadrantProjector, SequenceTreeRequestGenerator
from request import QuadrantProjectionRequest, SequenceRequestCapsule
from util import IdFactory


class BishopTreeRequestGenerator(
    SequenceTreeRequestGenerator[Bishop]
):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Bishop from a set of SequenceRequests
            built for each Quadrant.

     Attributes:
        root: VectorNode
        step_function: QuadrantProjector
        
     Provides:
        sequence_requests: Tuple[SequenceRequest]

     Super Class:
        TraversalRankTreeGenerator
     """
    
    def __init__(
            self,
            root: VectorNode,
            step_function: Optional[QuadrantProjector] | None = None,
    ):
        """
        Args:
            root: VectorNode
            step_function: Optional[QuadrantProjector]
        """
        super().__init__(
            root=root,
            step_function=step_function or QuadrantProjector(),
        )
    
    @property
    def step_function(self) -> QuadrantProjector:
        return cast(QuadrantProjector, super().step_function)
        
    @property
    def northeast_sequence_request(self) -> SequenceRequestCapsule:
        return SequenceRequestCapsule(
            step_function=self.step_function,
            terminus=QuadrantTerminus.NORTHEAST.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=QuadrantProjectionRequest(
                origin=self.root,
                x_step = QuadrantStepFunction.NORTHEAST.x_step,
                slope = QuadrantStepFunction.NORTHEAST.slope,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            )
        )

    @property
    def northwest_sequence_request(self) -> SequenceRequestCapsule:
        return SequenceRequestCapsule(
            step_function=self.step_function,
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
            step_function=self.step_function,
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
        return  SequenceRequestCapsule(
            step_function=self.step_function,
            terminus=QuadrantTerminus.SOUTHWEST.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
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
                self.northeast_sequence_request,
                self.northwest_sequence_request,
                self.southeast_sequence_request,
                self.southwest_sequence_request,
             ]
        )