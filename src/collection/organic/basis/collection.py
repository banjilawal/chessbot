# src/collection.organic/basis/collection.py

"""
Module: collection.organic.basis.collection
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, Iterator, List, Optional, Tuple, TypeVar

from collection import OrganicDataStruct

T = TypeVar("T")


class Basis(OrganicDataStruct[T], ABC, Generic[T]):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  Immutable unordered set of items.

    Attributes:
        items: Tuple[T,...]

    Provides:

    Super Class:
        OrganicDataStruct
    """
    _items: Tuple[T,...]
    
    def __init__(self, items: Optional[Tuple[T,...]] | None = None):
        super().__init__()
        self._items = items or Tuple()
        
    @property
    def items(self) -> Tuple[T,...]:
        return self._items
    
    @property
    def size(self) -> int:
        return len(self._items)
    
    @property
    def is_empty(self) -> bool:
        return self.size == 0
    
    @property
    def is_not_empty(self) -> bool:
        return not self.is_empty
    
    @property
    def iterator(self) -> Iterator[T]:
        return iter(self._items)

    @property
    def to_list(self) -> List[T]:
        return [item for item in self._items]
    
    
