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
from operation import RequestGenerator
from request import PawnTopologyCategory, PawnTopologyRequest
from util import IdFactory


class PawnTreeRequestGenerator(RequestGenerator[Pawn]):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Pawn from a set of SequenceRequests
            built for each Quadrant.

     Attributes:
        root: VectorNode
        category: PawnTopologyCategory
        
     Provides:
        pawn_topology_request(self) -> PawnTopologyRequest
        
     Super Class:
        TreeRequestGenerator
     """
    _root: VectorNode
    _category: PawnTopologyCategory
    
    def __init__(
            self,
            root: VectorNode,
            category: PawnTopologyCategory,
    ):
        """
        Args:
            root: VectorNode
            category: PawnTopologyCategory
        """
        super().__init__(root=root)
        self._root = root
        self._category = category
    
    @property
    def category(self) -> PawnTopologyCategory:
        return self._category
    
    @property
    def basis(self) -> VectorBasis:
        vectors: List[Vector] = []
        
        # Fill the list for a pawn which is opening.
        if self.category == PawnTopologyCategory.OPENING:
            vectors = Offset.OPENING_PAWN_MANEUVER.basis.to_list
            vectors.extend(Offset.OPENING_PAWN_ATTACK.basis.to_list)
        # Fill the list for a pawn which has already moved.
        if self.category == PawnTopologyCategory.DEVELOPED:
            vectors = Offset.DEVELOPED_PAWN_MANEUVER.basis.to_list
            vectors.extend(Offset.DEVELOPED_PAWN_ATTACK.basis.to_list)
        # Send the basis set.
        return VectorBasis(Tuple(vectors))
        
    @property
    def pawn_topology_request(self) -> PawnTopologyRequest:
        request = PawnTopologyRequest(
                root=self.root,
                offsets = self.basis,
                id=IdFactory.next_id(class_name="Request"),
        )
        return request