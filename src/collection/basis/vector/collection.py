# src/collection/basis/vector/basis.py

"""
Module: collection.basis.vector.basis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Iterator, List, Optional, Tuple, cast

from collection import Basis
from domain.model import Vector


class VectorBasis(Basis[Vector]):
    """
    Role:
        - Data Holder
        - Data protection

    Responsibilities:
        1.  Immutable unordered set of vectors.

    Attributes:
        items: Tuple[Vector, ...]

    Provides:

    Super Class:
        Collection
    """
    
    def __init__(self, items: Optional[Tuple[Vector, ...]] | None = None):
        """
        Args:
            items: Optional[Tuple[Vector, ...]]
        """
        super().__init__(items=items or Tuple())
        
    @property
    def items(self) -> Tuple[Vector, ...]:
        return cast(Tuple[Vector, ...], super().items)
    
    @property
    def iterator(self) -> Iterator[Vector]:
        return iter(self.items)
    
    @property
    def to_list(self) -> List[Vector]:
        return [item for item in self._items]

        
        