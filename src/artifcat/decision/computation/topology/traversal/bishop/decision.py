# src/artifact/decision/computation/topology/traversal/bishop/decision.py

"""
Module: artifact.decision.computation.topology.traversal.bishop.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import Permission, TraversalTopologyDecision
from request import BishopTopologyPermissionRequest, BishopTopologyRequest


class BishopTopologyDecision(
    TraversalTopologyDecision[BishopTopologyPermissionRequest, BishopTopologyRequest]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a BishopTopology transaction is permitted.

    Attributes:
        permission: Permission
        exception: Optional[Exception]
        transaction_request: Optional[BishopTopologyRequest]
        permission_request: Optional[BishopTopologyPermissionRequest]
        
    Provides:

    Super Class:
        TraversalTopologyDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[BishopTopologyRequest] | None = None,
            permission_request: Optional[BishopTopologyPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[BishopTopologyRequest]
            permission_request: Optional[BishopTopologyPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[BishopTopologyRequest]:
        return cast(BishopTopologyRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[BishopTopologyPermissionRequest]:
        return cast(BishopTopologyPermissionRequest, super().permission_request)