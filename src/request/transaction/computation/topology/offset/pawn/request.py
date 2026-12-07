# src/request/transaction/computation/topology/offset/pawn/request.py

"""
Module: request.transaction.computation.topology.offset.pawn.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Dict, List

from collection import Basis, VectorBasis
from domain import Offset, VectorNode
from request import PawnTopologyRequest


class OpeningPawnTopologyRequest(PawnTopologyRequest):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
        id: int
        origin: VectorNode
        offsets: VectorSet

     Provides:

     Super Class:
        PawnTopologyRequest
     """
    _offset_table: Dict[str, VectorBasis] = {}
    
    def __init__(
            self,
            id: int,
            origin: VectorNode,
            offsets: VectorBasis = Offset.OPENING_PAWN_MANEUVER.basis,
    ):
        """
        Args:
            id: int
            origin: VectorNode
            offsets: VectorSet
        """
        super().__init__(id=id, origin=origin, offsets=offsets)
        self._offset_table = {
            "opening_attack_basis": Offset.OPENING_PAWN_MANEUVER.basis,
            "developed_maneuver_basis": Offset.DEVELOPED_PAWN_MANEUVER.basis,
            "developed_attack_basis": Offset.DEVELOPED_PAWN_ATTACK.basis,
        }
    
    @property
    def opening_maneuver_basis(self) -> VectorBasis:
        return super().offsets
    
    @property
    def opening_attack_basis(self) -> VectorBasis:
        return self._offset_table["opening_attack_basis"]
    
    @property
    def developed_maneuver_basis(self) -> VectorBasis:
        return self._offset_table["developed_maneuver_basis"]
    
    @property
    def developed_attack_basis(self) -> VectorBasis:
        return self._offset_table["developed_attack_basis"]
    
    @property
    def opening_offsets(self) -> List[VectorBasis]:
        return [
            self.opening_maneuver_basis,
            self.opening_attack_basis
        ]
    
    @property
    def developed_offsets(self) -> List[VectorBasis]:
        return [
            self.developed_maneuver_basis,
            self.developed_attack_basis
        ]
    
    @property
    def offsets(self) -> VectorBasis:
        return self.opening_maneuver_basis
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, OpeningPawnTopologyRequest):
            return self.id == other.id
        return False