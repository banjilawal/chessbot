# src/request/transaction/maneuver/request.py

"""
Module: request.transaction.maneuver.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from domain import Path, Token
from request import TransactionRequest

T = TypeVar("T", bound="MotionResult")

class MotionRequest(TransactionRequest[T], ABC, Generic[T]):
    """
     Role:
         -  Messaging

     Responsibilities:
         1. Provide details about a maneuver job.

     Attributes:
        token: Token
        path: Path
        
     Provides:
     
     Super Class:
        TransactionRequest
     """
    _path: Path
    _traveler: Token

    
    def __init__(
            self,
            id: int,
            path: Path,
            traveler: Token,

    ):
        """
        Args:
            id: int
            path: Path
            traveler: Token
        """
        super().__init__(id=id)
        self._path = path
        self._traveler = traveler
    
    @property
    def path(self) -> Path:
        return self._path

    @property
    def traveler(self) -> Token:
        return self._traveler
    
    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, MotionRequest):
            return self.id == other.id
        return False