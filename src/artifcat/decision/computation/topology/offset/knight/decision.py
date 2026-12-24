# src/artifact/decision/computation/topology/offset/knight/decision.py

"""
Module: artfifact.decision.computation.topology.offset.knight.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import OffsetTopologyDecision, Permission
from request import KnightTopologyPermissionRequest, KnightTopologyRequest


class KnightTopologyDecision(
    OffsetTopologyDecision[
        KnightTopologyPermissionRequest,
        KnightTopologyRequest,
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:
        transaction_request: KnightTopologyRequest
        permission_request: KnightTopologyPermissionRequest
        
    Provides:

    Super Class:
        OffsetTopologyDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[KnightTopologyRequest] | None = None,
            permission_request: Optional[KnightTopologyPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[KnightTopologyRequest]
            permission_request: Optional[KnightTopologyPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[KnightTopologyRequest]:
        return cast(KnightTopologyRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[KnightTopologyPermissionRequest]:
        return cast(KnightTopologyPermissionRequest, super().transaction_request)