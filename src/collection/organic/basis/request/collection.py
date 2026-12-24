# src/collection.organic/basis/request/collection.py

"""
Module: collection.organic.basis.request.collection
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Tuple, cast

from collection import Basis
from request import SequenceRequest


class SequenceRequestBasis(Basis[T], Genric[T]):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  Immutable unordered set of SequenceRequests.

    Attributes:
        items: Tuple[T, ...]

    Provides:

    Super Class:
        Basis
    """
    
    def __init__(self, items: Optional[Tuple[T, ...]] | None = None):
        """
        Args:
            items: Optional[Tuple[T, ...]]
        """
        super().__init__(items=items or Tuple())
        
    @property
    def items(self) -> Tuple[T, ...]:
        return super().items


        
        