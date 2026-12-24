# src/collection.organic/basis/request/diagonal/collection.py

"""
Module: collection.organic.basis.request.diagonal.collection
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Tuple, cast

from collection import SequenceRequestBasis
from request import DiagonalSequenceRequest


class DiagonalSequenceRequestBasis(
    SequenceRequestBasis[
        DiagonalSequenceRequest
    ]
):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  Immutable unordered set of DiagonalSequenceRequest

    Attributes:
        items: Tuple[DiagonalSequenceRequest, ...]

    Provides:

    Super Class:
        SequenceRequestBasis
    """
    
    def __init__(self, items: Optional[Tuple[DiagonalSequenceRequest, ...]] | None = None):
        """
        Args:
            items: Optional[Tuple[DiagonalSequenceRequest, ...]]
        """
        super().__init__(items=items or Tuple())
        
    @property
    def items(self) -> Tuple[DiagonalSequenceRequest, ...]:
        return cast(Tuple[DiagonalSequenceRequest, ...], super().items)


        
        