# src/collection.organic/basis/vector/collection.py

"""
Module: collection.organic.basis.vector.collection
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Tuple

from collection import Basis
from domain import Vector


class VectorBasis(Basis[Vector]):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  Immutable unordered set of vectors.

    Attributes:
        items: Tuple[Vector, ...]

    Provides:

    Super Class:
        Basis
    """
    
    def __init__(self, items: Optional[Tuple[Vector, ...]] | None = None):
        """
        Args:
            items: Optional[Tuple[Vector, ...]]
        """
        super().__init__(items=items or Tuple())
        
    @property
    def items(self) -> Tuple[Vector, ...]:
        return super().items


        
        