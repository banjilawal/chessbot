# src/artifact/decision/computation/topology/traversal/rook/decision.py

"""
Module: artfifact.decision.computation.topology.traversal.rook.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import TraversalTopologyDecision, Permission
from request import RookTopologyPermissionRequest, RookTopologyRequest


class RookTopologyDecision(
    TraversalTopologyDecision[
        RookTopologyPermissionRequest,
        RookTopologyRequest,
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:
        transaction_request: RookTopologyRequest
        permission_request: RookTopologyPermissionRequest
        
    Provides:

    Super Class:
        TraversalTopologyDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[RookTopologyRequest] | None = None,
            permission_request: Optional[RookTopologyPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[RookTopologyRequest]
            permission_request: Optional[RookTopologyPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[RookTopologyRequest]:
        return cast(RookTopologyRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[RookTopologyPermissionRequest]:
        return cast(RookTopologyPermissionRequest, super().transaction_request)