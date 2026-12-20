# src/operation/computation/generator/traversal/rook/generator/traversal.py

"""
Module: operation.computation.generator.traversal.rook.generator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Tuple, cast

from domain import AxialDelta, Rook, AxialTerminus, VectorNode
from operation import AxialProjector, SequenceTreeRequestGenerator
from request import AxialProjectionRequest, SequenceRequest
from util import IdFactory


class RookTreeRequestGenerator(
    SequenceTreeRequestGenerator[Rook]
):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Rook from a set of SequenceRequests
            built for each Axial.

     Attributes:
        root: VectorNode
        sequencer: AxialProjector

     Provides:
        sequence_requests: Tuple[SequenceRequest]

     Super Class:
        TraversalRankTreeGenerator
     """
    
    def __init__(
            self,
            root: VectorNode,
            sequencer: Optional[AxialProjector] | None = None,
    ):
        """
        Args:
            root: VectorNode
            sequencer: Optional[AxialProjector]
        """
        super().__init__(
            root=root,
            sequencer=sequencer or AxialProjector(),
        )
    
    @property
    def sequencer(self) -> AxialProjector:
        return cast(AxialProjector, super().sequencer)
        
    @property
    def east_sequence_request(self) -> SequenceRequest:
        return SequenceRequest(
            sequencer=AxialProjector(),
            terminus=AxialTerminus.EAST.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=AxialProjectionRequest(
                origin=self.root,
                delta=AxialDelta.EAST.vector,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            ),
        )

    @property
    def north_sequence_request(self) -> SequenceRequest:
        return SequenceRequest(
            sequencer=AxialProjector(),
            terminus=AxialTerminus.NORTH.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=AxialProjectionRequest(
                origin=self.root,
                delta=AxialDelta.NORTH.vector,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            ),
        )

    @property
    def west_sequence_request(self) -> SequenceRequest:
        return SequenceRequest(
            sequencer=AxialProjector(),
            terminus=AxialTerminus.WEST.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=AxialProjectionRequest(
                origin=self.root,
                delta=AxialDelta.WEST.vector,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            ),
        )

    @property
    def south_sequence_request(self) -> SequenceRequest:
        return SequenceRequest(
            sequencer=AxialProjector(),
            terminus=AxialTerminus.SOUTH.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=AxialProjectionRequest(
                origin=self.root,
                delta=AxialDelta.SOUTH.vector,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            ),
        )

        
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