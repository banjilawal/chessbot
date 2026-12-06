# src/collection/stack/account/collection.py

"""
Module: collection.stack.account.collection
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Iterator, List, Optional, cast

from collection import Stack
from domain import Account


class AccountStack(Stack[Account]):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  Stack of immutable, unique Account objects.

    Attributes:
        items: List[Account]
        iterator: Iterator[Account]

    Provides:
        is_empty: bool
        is_not_empty: bool

    Super Class:
        DataStruct
    """
    
    def __init__(self, items: Optional[List[Account]] | None = None):
        super().__init__(items=items or [])
        
    @property
    def items(self) -> List[Account]:
        return cast(List[Account], super().items)
    
    @property
    def iterator(self) -> Iterator[Account]:
        return iter(self.items)
    
    
