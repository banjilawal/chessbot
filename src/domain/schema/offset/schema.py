# src/domain/schema/offset/schema.py

"""
Module: domain.schema.offset.schema
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from enum import Enum
from typing import List

from collection import Basis, VectorBasis
from domain import Schema, Vector


class Offset(Schema, Enum):
    """
    Role:
        -   Metadata

    Responsibilities:
        1.  Static information which defines an OffsetTopology Basis set.

    Attributes:
        basis: VectorBasis
        
    Provides:

    Super Class:
        Schema
    """
    
    def __new__(
            cls,
            basis: VectorBasis,
    ):
        """
        Args:
            basis: Dict[str: VectorOffset]
        """
        obj = object.__new__(cls)
        obj._basis = VectorBasis
        return obj
    
    KNIGHT = (
        VectorBasis(
            (
                Vector(1, 2), Vector(-1, 2), Vector(1, -2), Vector(-1, -2),
                Vector(2, 1), Vector(2, -1), Vector(-2, 1), Vector(-2, -1),
            )
        )
    )
    KING = (
        VectorBasis(
            (
                Vector(1, 0), Vector(-1, 0), Vector(0, 1),
                Vector(1, 1), Vector(-1, 1), Vector(-1, -1), Vector(1, -1)
            )
        )
    )
    DEVELOPED_PAWN_MANEUVER = (
        VectorBasis(
            (Vector(x=0, y=1),)
        )
    )
    OPENING_PAWN_MANEUVER = (
        VectorBasis(
            (Vector(x=0, y=1), Vector(x=0, y=2),)
        )
    )
    DEVELOPED_PAWN_ATTACK = (
        VectorBasis(
            (Vector(x=-1, y=1), Vector(x=1, y=1),)
        )
    )
    OPENING_PAWN_ATTACK = (
        VectorBasis(
            (
                Vector(x=-1, y=1), Vector(x=1, y=1),
                Vector(x=-1, y=2), Vector(x=1, y=2),
            )
        )
    )
    DEVELOPED_PAWN = (
        VectorBasis(
            (
                Vector(x=0, y=1), Vector(x=-1, y=1),  Vector(x=1, y=1),
            )
        )
    )
    OPENING_PAWN = (
        VectorBasis(
            (
                Vector(x=0, y=1), Vector(x=0, y=2),
                Vector(x=-1, y=1), Vector(x=1, y=1),
                Vector(x=-1, y=2), Vector(x=1, y=2),
            )
        )
    )

    @property
    def basis(self) -> VectorBasis:
        return self.basis
    
    @classmethod
    def developed_pawn_basis(cls) -> VectorBasis:
        vectors: List[Vector] = []
        vectors.append(cls.DEVELOPED_PAWN_MANEUVER.basis.to_list)
        vectors.extend(cls.DEVELOPED_PAWN_ATTACK.basis.to_list)
        return VectorBasis(tuple(vectors))
    
    @classmethod
    def opening_pawn_basis(cls) -> VectorBasis:
        vectors: List[Vector] = []
        vectors.append(cls.OPENING_PAWN_MANEUVER.basis.to_list)
        vectors.extend(cls.OPENING_PAWN_ATTACK.basis.to_list)
        return VectorBasis(tuple(vectors))
    

