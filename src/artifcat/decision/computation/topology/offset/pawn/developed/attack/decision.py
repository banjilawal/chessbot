# src/artifact/decision/computation/topology/offset/pawn/developed/attack/decision.py

"""
Module: artifact.decision.computation.topology.offset.pawn.developed.attack.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import DevelopedPawnTopologyDecision, Permission
from request import DevelopedAttackTopologyPermissionRequest, DevelopedAttackTopologyRequest

class DevelopedAttackTopologyDecision(
    DevelopedPawnTopologyDecision[
        DevelopedAttackTopologyPermissionRequest,
        DevelopedAttackTopologyRequest,
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a DevelopedPawnAttackTopology transaction is permitted.

    Attributes:
        permission: Permission
        exception: Optional[Exception]
        transaction_request: Optional[DevelopedAttackTopologyRequest]
        permission_request: Optional[DevelopedAttackTopologyPermissionRequest]
        
    Provides:

    Super Class:
        DevelopedPawnTopologyDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[DevelopedAttackTopologyRequest] | None = None,
            permission_request: Optional[DevelopedAttackTopologyPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[DevelopedAttackTopologyRequest]
            permission_request: Optional[DevelopedAttackTopologyPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[DevelopedAttackTopologyRequest]:
        return cast(DevelopedAttackTopologyRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[DevelopedAttackTopologyPermissionRequest]:
        return cast(DevelopedAttackTopologyPermissionRequest, super().permission_request)