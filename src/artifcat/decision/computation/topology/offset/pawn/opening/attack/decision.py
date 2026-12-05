# src/artifact/decision/computation/topology/offset/pawn/opening/attack/decision.py

"""
Module: artifact.decision.computation.topology.offset.pawn.opening.attack.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import OpeningPawnTopologyDecision, Permission
from request import OpeningAttackTopologyPermissionRequest, OpeningAttackTopologyRequest

class OpeningAttackTopologyDecision(
    OpeningPawnTopologyDecision[
        OpeningAttackTopologyPermissionRequest,
        OpeningAttackTopologyRequest,
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if an OpeningPawnAttackTopology transaction is permitted.

    Attributes:
        permission: Permission
        exception: Optional[Exception]
        transaction_request: Optional[OpeningAttackTopologyRequest]
        permission_request: Optional[OpeningAttackTopologyPermissionRequest]
        
    Provides:

    Super Class:
        OpeningPawnTopologyDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[OpeningAttackTopologyRequest] | None = None,
            permission_request: Optional[OpeningAttackTopologyPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[OpeningAttackTopologyRequest]
            permission_request: Optional[OpeningAttackTopologyPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[OpeningAttackTopologyRequest]:
        return cast(OpeningAttackTopologyRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[OpeningAttackTopologyPermissionRequest]:
        return cast(OpeningAttackTopologyPermissionRequest, super().permission_request)