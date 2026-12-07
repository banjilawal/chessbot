# src/operation/computation/generator/pawn/generator.py

"""
Module: operation.computation.generator.pawn.generator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import List, Tuple

from collection import VectorBasis
from domain import Offset, Pawn, Vector, VectorNode
from request import PawnTopologyRequest
from util import IdFactory


class PawnTreeRequestGenerator([Pawn]):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Pawn from a set of SequenceRequests
            built for each Quadrant.

     Attributes:
        root: VectorNode
        step_function: QuadrantProjector
        
     Provides:
        sequence_requests: Tuple[SequenceRequest]

     Super Class:
        TreeRequestGenerator
     """
    _root: VectorNode
    _basis_type: str
    
    def __init__(
            self,
            root: VectorNode,
            basis_type: str ,
    ):
        """
        Args:
            root: VectorNode
            step_function: Optional[QuadrantProjector]
        """
        self._root = root
        self._basis_type = basis_type
        
    @property
    def root(self) -> VectorNode:
        return self._root
    
    @property
    def basis_type(self) -> str:
        return self._basis_type
    
    @property
    def basis(self) -> VectorBasis:
        vector_list: List[Vector] = []
        if self.basis_type == "opening":
            vector_list = Offset.OPENING_PAWN_MANEUVER.basis.to_list
            vector_list.extend(Offset.OPENING_PAWN_ATTACK.basis.to_list)
        if self.basis_type == "developed":
            vector_list = Offset.DEVELOPED_PAWN_MANEUVER.basis.to_list
            vector_list.extend(Offset.DEVELOPED_PAWN_ATTACK.basis.to_list)
        return VectorBasis(Tuple(vector_list))
        
    @property
    def pawn_topology_request(self) -> PawnTopologyRequest:
        request = PawnTopologyRequest(
                root=self.root,
                offsets = self.basis,
                id=IdFactory.next_id(class_name="Request"),
        )
        return request