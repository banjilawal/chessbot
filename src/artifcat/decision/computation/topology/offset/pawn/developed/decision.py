# src/artifact/decision/computation/topology/offset/pawn/developed/decision.py

"""
Module: artfifact.decision.computation.topology.offset.pawn.developed.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import PawnTopologyDecision, Permission
from request import DevelopedTopologyPermissionRequest, DevelopedTopologyRequest


class DevelopedTopologyDecision(
    PawnTopologyDecision[
        DevelopedTopologyPermissionRequest,
        DevelopedTopologyRequest
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:
        transaction_request: DevelopedTopologyRequest
        permission_request: DevelopedTopologyPermissionRequest
        
    Provides:

    Super Class:
        PawnTopologyDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[DevelopedTopologyRequest] | None = None,
            permission_request: Optional[DevelopedTopologyPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[DevelopedTopologyRequest]
            permission_request: Optional[DevelopedTopologyPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[DevelopedTopologyRequest]:
        return cast(DevelopedTopologyRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[DevelopedTopologyPermissionRequest]:
        return cast(DevelopedTopologyPermissionRequest, super().transaction_request)