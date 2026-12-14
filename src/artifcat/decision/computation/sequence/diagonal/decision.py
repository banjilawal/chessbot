# src/artifact/decision/computation/sequence/diagonal/decision.py

"""
Module: artfifact.decision.computation.sequence.diagonal.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, Optional, TypeVar

from artifcat import Permission, SequenceDecision
from request import DiagonalSequencePermissionRequest, DiagonalSequenceRequest

P = TypeVar("P", bound="DiagonalSequencePermissionRequest")
T = TypeVar("T", bound="DiagonalSequenceRequest")

class DiagonalSequenceDecision(SequenceDecision[P, T], ABC, Generic[P, T]):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:

    Provides:

    Super Class:
        SequenceDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[T] | None = None,
            permission_request: Optional[P] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            permission_request: Optional[P]
            transaction_request: Optional[T]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )