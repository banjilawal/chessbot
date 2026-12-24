# src/artifact/decision/computation/topology/offset/pawn/decision.py

"""
Module: artfifact.decision.computation.topology.offset.pawn.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, Optional, TypeVar, cast

from artifcat import OffsetTopologyDecision, Permission
from request import PawnTopologyPermissionRequest, PawnTopologyRequest

P = TypeVar("P", bound="PawnTopologyPermissionRequest")
T = TypeVar("T", bound="PawnTopologyRequest")

class PawnTopologyDecision(
    OffsetTopologyDecision[P , T], ABC, Generic[P, T]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:
        transaction_request: T
        permission_request: P
        
    Provides:

    Super Class:
        OffsetTopologyDecision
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
            transaction_request: Optional[T]
            permission_request: Optional[P]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    #
    # @property
    # def transaction_request(self) -> Optional[T]:
    #     return cast(T, super().transaction_request)
    #
    # @property
    # def permission_request(self) -> Optional[P]:
    #     return cast(P, super().transaction_request)