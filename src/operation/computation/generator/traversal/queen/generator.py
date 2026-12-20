# src/request/transaction/computation/topology/traversal/queen/request.py

"""
Module: request.transaction.computation.topology.traversal.queen.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Tuple, cast

from domain import AxialDelta, AxialTerminus, DiagonalTerminus, DiagonalStepFunction, Queen, VectorNode
from operation import AxialProjector, DiagonalProjector, SequenceTreeRequestGenerator
from request import AxialProjectionRequest, DiagonalProjectionRequest, SequenceRequest
from util import IdFactory


class QueenTreeRequestGenerator(
    SequenceTreeRequestGenerator[Queen]
):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Queen from a set of SequenceRequests
            built for each Diagonal and Axial.

     Attributes:
        root: VectorNode
        axial_sequencer: AxialProjector
        diagonal_sequencer: DiagonalProjector

     Provides:
        sequence_requests: Tuple[SequenceRequest]

     Super Class:
        TraversalRankTreeGenerator
     """
    _axial_sequencer: AxialProjector
    
    def __init__(
            self,
            root: VectorNode,
            axial_sequencer: Optional[AxialProjector] | None = None,
            diagonal_sequencer: Optional[DiagonalProjector] | None = None,
    ):
        """
        Args:
            root: VectorNode
            axial_sequencer: Optional[AxialProjector]
            diagonal_sequencer: Optional[DiagonalProjector]
        """
        super().__init__(
            root=root,
            sequencer=axial_sequencer or AxialProjector(),
        )
        self._diagonal_sequencer = diagonal_sequencer or DiagonalProjector()
        
    @property
    def axial_sequencer(self) -> AxialProjector:
        return cast(AxialProjector, super().sequencer)
    
    @property
    def diagonal_sequencer(self) -> DiagonalProjector:
        return self._diagonal_sequencer
    
    @property
    def east_sequence_request(self) -> SequenceRequest:
        return SequenceRequest(
            sequencer=self.axial_sequencer,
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
            sequencer=self.axial_sequencer,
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
            sequencer=self.axial_sequencer,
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
            sequencer=self.axial_sequencer,
            terminus=AxialTerminus.SOUTH.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=AxialProjectionRequest(
                origin=self.root,
                delta=AxialDelta.SOUTH.vector,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            ),
        )

    
    @property
    def northeast_sequence_request(self) -> SequenceRequest:
        return SequenceRequest(
            sequencer=self._diagonal_sequencer,
            terminus=DiagonalTerminus.NORTHEAST.vector,
            id=IdFactory.next_id(class_name="TreeRequest"),
            projection_request=DiagonalProjectionRequest(
                origin=self.root,
                x_step=DiagonalStepFunction.NORTHEAST.x_step,
                slope=DiagonalStepFunction.NORTHEAST.slope,
                id=IdFactory.next_id(class_name="SequenceRequest"),
            )
        )

    
    @property
    def northwest_sequence_request(self) -> SequenceRequest:
        return SequenceRequest(
            sequencer=self._diagonal_sequencer,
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
            sequencer=self._diagonal_sequencer,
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
        return SequenceRequest(
            sequencer=self._diagonal_sequencer,
            terminus=DiagonalTerminus.SOUTHWEST.vector,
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
    def sequencer(self) -> AxialProjector:
        return self.axial_sequencer