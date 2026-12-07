# src/request/transaction/computation/topology/pawn/request.py

"""
Module: request.transaction.computation.topology.pawn.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from collection import VectorBasis
from domain import Offset, Pawn, VectorNode
from request import OffsetTopologyRequest


class PawnTopologyRequest(OffsetTopologyRequest[Pawn]):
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
        OffsetTopologyRequest
     """
    
    def __init__(
            self,
            id: int,
            origin: VectorNode,
            offsets: VectorBasis,
    ):
        """
        Args:
            id: int
            origin: VectorNode
            offsets: VectorSet
        """
        super().__init__(id=id, origin=origin, offsets=offsets)
        self.Offset = None
    
    @property
    def basis_name(self) -> str:
        name: str = "unknow"
        
        if self.offsets == Offset.OPENING_PAWN_MANEUVER.basis:
            name = "opening_maneuver_basis"
        if self.offsets == Offset.OPENING_PAWN_ATTACK.basis:
            name = "openin_attack_basis"
        if self.offsets == Offset.DEVELOPED_PAWN_MANEUVER.basis:
            name = "developed_maneuver_basis"
        if self.offsets == Offset.DEVELOPED_PAWN_ATTACK.basis:
            name = "developed_attack_basis"
        return name
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, PawnTopologyRequest):
            return self.id == other.id
        return False