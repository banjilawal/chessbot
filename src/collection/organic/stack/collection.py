# src/collection/organic/stack/collection.py

"""
Module: collection.organic.stack.collection
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, Iterator, List, Optional, TypeVar

from collection import OrganicDataStruct
from domain import Model

T = TypeVar("T", bound="Model")


class Stack(OrganicDataStruct[T], ABC, Generic[T]):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  Stack of immutable, unique items

    Attributes:
        items: List[T]

    Provides:

    Super Class:
        OrganicDataStruct
    """
    _items: List[T]
    
    def __init__(self, items: Optional[List[T]] | None = None):
        super().__init__()
        self._items = items or []
        
    @property
    def items(self) -> List[T]:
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
    
    
