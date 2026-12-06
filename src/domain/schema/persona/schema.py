# src/domain/schema/persona/schema.py

"""
Module: domain.schema.persona.schema
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

import sys
from enum import Enum
from typing import List, Optional

from domain.model import Vector


class Persona(Enum):
    """
    Role:
        -   Metadata

    Responsibilities:
        1.  Static information for defining a Rank's constants.

    Attributes:
        quota: int
        ransom: int
        designation: str

    Provides:

    Super Class:
        Enum
    """
    
    def __new__(
            cls,
            designation: str,
            quota: int,
            ransom: int,
    ):
        """
        Args:
            designation: str
            quota: int
            ransom: int
        """
        obj = object.__new__(cls)
        obj._designation = designation
        obj._quota = quota
        obj._ransom = ransom
        return obj
    
    PAWN = ("P", 8, 1,)
    BISHOP = ("B", 2, 3,)
    ROOK = ("C", 2, 5,)
    KNIGHT = ("N", 2, 3,)
    KING = ("K", 1, sys.maxsize,)
    QUEEN = ("Q", 1, 9,)
    
    @property
    def designation(self) -> str:
        return self._designation
    
    @property
    def quota(self) -> int:
        return self._quota
    
    @property
    def ransom(self) -> int:
        return self._ransom
    
    def __str__(self) -> str:
        return (
            f"Rank["
            f"{self._designation} "
            f"per_rank:{self._quota} "
            f"value:{self._ransom} "
            f"] "
        )

