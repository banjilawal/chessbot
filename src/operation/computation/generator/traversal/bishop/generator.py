# src/operation/computation/generator/traversal/bishop/generator/traversal.py

"""
Module: operation.computation.generator.traversal.bishop.generator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Tuple, cast

from domain import Bishop, DiagonalTerminus, DiagonalStepFunction, VectorNode
from operation import DiagonalProjector, SequenceTreeRequestGenerator
from request import DiagonalProjectionRequest, SequenceRequest
from util import IdFactory


class BishopTreeRequestGenerator(
    SequenceTreeRequestGenerator[Bishop]
):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Bishop from a set of SequenceRequests
            built for each Diagonal.

     Attributes:
        root: VectorNode
        sequencer: DiagonalProjector
        
     Provides:
        sequence_requests: Tuple[SequenceRequest]

     Super Class:
        TraversalRankTreeGenerator
     """
    
    def __init__(
            self,
            root: VectorNode,
    ):
        """
        Args:
            root: VectorNode
            sequencer: Optional[DiagonalProjector]
        """
        super().__init__(
            root=root,
            sequencer=sequencer or DiagonalProjector(),
        )
    
    @property
    def sequencer(self) -> DiagonalProjector:
        return cast(DiagonalProjector, super().sequencer)
        
    @property
    def northeast_sequence_request(self) -> SequenceRequest:
        return SequenceRequest(
            sequencer=self.sequencer,
            terminus=DiagonalTerminus.NORTHEAST.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=DiagonalProjectionRequest(
                origin=self.root,
                x_step = DiagonalStepFunction.NORTHEAST.x_step,
                slope = DiagonalStepFunction.NORTHEAST.slope,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            )
        )

    @property
    def northwest_sequence_request(self) -> SequenceRequest:
        return SequenceRequest(
            sequencer=self.sequencer,
            terminus=DiagonalTerminus.NORTHWEST.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=DiagonalProjectionRequest(
                origin=self.root,
                x_step=DiagonalStepFunction.NORTHWEST.x_step,
                slope=DiagonalStepFunction.NORTHWEST.slope,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            )
        )
    
    @property
    def southeast_sequence_request(self) -> SequenceRequest:
        return SequenceRequest(
            sequencer=self.sequencer,
            terminus=DiagonalTerminus.SOUTHEAST.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=DiagonalProjectionRequest(
                origin=self.root,
                x_step=DiagonalStepFunction.SOUTHEAST.x_step,
                slope=DiagonalStepFunction.SOUTHEAST.slope,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            )
        )

    @property
    def southwest_sequence_request(self) -> SequenceRequest:
        return  SequenceRequest(
            sequencer=self.sequencer,
            terminus=DiagonalTerminus.SOUTHWEST.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=DiagonalProjectionRequest(
                origin=self.root,
                x_step=DiagonalStepFunction.SOUTHWEST.x_step,
                slope=DiagonalStepFunction.SOUTHWEST.slope,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            )
        )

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