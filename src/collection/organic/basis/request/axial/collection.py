# src/collection.organic/basis/request/axial/collection.py

"""
Module: collection.organic.basis.request.axial.collection
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, Tuple, cast

from collection import SequenceRequestBasis
from request import AxialSequenceRequest


class AxialSequenceRequestBasis(
    SequenceRequestBasis[
        AxialSequenceRequest
    ]
):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  Immutable unordered set of AxialSequenceRequest

    Attributes:
        items: Tuple[AxialSequenceRequest, ...]

    Provides:

    Super Class:
        SequenceRequestBasis
    """
    
    def __init__(self, items: Optional[Tuple[AxialSequenceRequest, ...]] | None = None):
        """
        Args:
            items: Optional[Tuple[AxialSequenceRequest, ...]]
        """
        super().__init__(items=items or Tuple())
        
    @property
    def items(self) -> Tuple[AxialSequenceRequest, ...]:
        return cast(Tuple[AxialSequenceRequest, ...], super().items)


        
        