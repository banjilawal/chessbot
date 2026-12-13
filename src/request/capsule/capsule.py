# src/request/transaction/capsule/capsule.py

"""
Module: request.transaction.capsule.capsule
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar


T = TypeVar("T", bound="Space")

class RequestCapsule(ABC, Generic[T]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
         id: int

     Provides:

     Super Class:
     """
    _step_function:
    def __init__(self, id: int):
        """
        Args:
            id: int
        """
        super().__init__(id)
        
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, RequestCapsule):
            return self.id == other.id
        return False