# src/request/permission/request.py

"""
Module: request.permission.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from request import TransactionRequest

T = TypeVar("T", bound="TransactionRequest")


class PermissionRequest(ABC, Generic[T]):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides a CrudPermitter with job details.

     Attributes:
         id: int
         authorization_applicant: T

     Provides:

     Super Class:
     """
    _id: int
    _authorization_applicant: T
    
    def __init__(
            self,
            id: int,
            authorization_applicant: T):
        """
        Args:
            id: int
            authorization_applicant: T
        """
        self._id = id
        self._authorization_applicant = authorization_applicant
        
    @property
    def id(self) -> int:
        return self._id
    
    @property
    def authorization_applicant(self) -> T:
        return self._authorization_applicant
    
    def __eq__(self, other) -> bool:
        if other is self: return True
        if other is None: return False
        if isinstance(other, PermissionRequest):
            return self.id == other.id
        return False