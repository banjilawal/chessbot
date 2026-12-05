# src/artifact/decision/computation/topology/traversal/queen/decision.py

"""
Module: artifact.decision.computation.topology.traversal.queen.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import Permission, TraversalTopologyDecision
from request import QueenTopologyPermissionRequest, QueenTopologyRequest


class QueenTopologyDecision(
    TraversalTopologyDecision[QueenTopologyPermissionRequest, QueenTopologyRequest]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a QueenTopology transaction is permitted.

    Attributes:
        permission: Permission
        exception: Optional[Exception]
        transaction_request: Optional[QueenTopologyRequest]
        permission_request: Optional[QueenTopologyPermissionRequest]
        
    Provides:

    Super Class:
        TraversalTopologyDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[QueenTopologyRequest] | None = None,
            permission_request: Optional[QueenTopologyPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[QueenTopologyRequest]
            permission_request: Optional[QueenTopologyPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[QueenTopologyRequest]:
        return cast(QueenTopologyRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[QueenTopologyPermissionRequest]:
        return cast(QueenTopologyPermissionRequest, super().permission_request)