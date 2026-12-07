# src/domain/schema/offset/schema.py

"""
Module: domain.schema.offset.schema
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from enum import Enum

from collection import VectorBasis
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
    ),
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

    @property
    def basis(self) -> VectorBasis:
        return self.basis
    

