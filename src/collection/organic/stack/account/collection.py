# src/collection/organic/stack/account/collection.py

"""
Module: collection.organic.stack.account.collection
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import List, Optional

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

    Provides:

    Super Class:
        Stack
    """
    
    def __init__(self, items: Optional[List[Account]] | None = None):
        super().__init__(items=items or [])
        
    @property
    def items(self) -> List[Account]:
        return super().items
    
    
