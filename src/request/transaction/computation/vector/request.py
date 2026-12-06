# src/request/transaction/computation/vector/request.py

"""
Module: request.transaction.computation.vector.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from domain import Model
from request import ComputationRequest

T = TypeVar("T", bound="Model")

class VectorComputationRequest(ComputationRequest[T], ABC, Generic[T]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide a Computer details about a job.

     Attributes:
         id: int

     Provides:

     Super Class:
        ComputationRequest
     """
    
    def __init__(self, id: int):
        """
        Args:
            id: int
        """
        super().__init__(id)
        
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, VectorComputationRequest):
            return self.id == other.id
        return False