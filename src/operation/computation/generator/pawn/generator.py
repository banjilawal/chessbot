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
from operation import PawnBasisCategory, TreeRequestGenerator
from request import OffsetTreeRequest
from util import IdFactory


class PawnTreeRequestGenerator(
    TreeRequestGenerator[OffsetTreeRequest]
):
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
    _category: PawnBasisCategory
    
    def __init__(
            self,
            root: VectorNode,
            category: PawnBasisCategory,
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
    def category(self) -> PawnBasisCategory:
        return self._category
    
    @property
    def basis(self) -> VectorBasis:
        vectors: List[Vector] = []
        
        # Branch for opening pawns.
        if self.category == PawnBasisCategory.OPENING:
            vectors = Offset.OPENING_PAWN_MANEUVER.basis.to_list
            vectors.extend(
                Offset.OPENING_PAWN_ATTACK.basis.to_list
            )
        # Branch for developed pawns
        if self.category == PawnBasisCategory.DEVELOPED:
            vectors = Offset.DEVELOPED_PAWN_MANEUVER.basis.to_list
            vectors.extend(
                Offset.DEVELOPED_PAWN_ATTACK.basis.to_list
            )
        # --- Generate a new Basis from the list. ---#
        return VectorBasis(Tuple(vectors))
        
    @property
    def tree_request(self) -> OffsetTreeRequest:
        return  OffsetTreeRequest(
                root=self.root,
                offsets = self.basis,
                id=IdFactory.next_id(class_name="Request"),
        )
