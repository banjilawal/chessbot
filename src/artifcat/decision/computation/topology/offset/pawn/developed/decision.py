# src/artifact/decision/computation/topology/offset/pawn/developed.decision.py

"""
Module: artifact.decision.computation.topology.offset.pawn.developed.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Generic, Optional, TypeVar

from artifcat import PawnTopologyDecision, Permission
from request import (
    DevelopedTopologyRequest, DevelopedTopologyPermissionRequest,
)

P = TypeVar("P", bound="DevelopedTopologyPermissionRequest")
T = TypeVar("T", bound="DevelopedTopologyRequest")

class DevelopedPawnTopologyDecision(PawnTopologyDecision[P, T], Generic[P, T]):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a DevelopedPawnTopology transaction is permitted.

    Attributes:
        permission: Permission
        exception: Optional[Exception]
        permission_request: Optional[P]
        transaction_request: Optional[T]
        
    Provides:

    Super Class:
        OffsetTopologyDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            permission_request: Optional[P] | None = None,
            transaction_request: Optional[T] | None = None,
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
