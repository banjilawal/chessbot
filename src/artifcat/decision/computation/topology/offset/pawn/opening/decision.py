# src/artifact/decision/computation/topology/offset/pawn/opening/decision.py

"""
Module: artfifact.decision.computation.topology.offset.pawn.opening.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import PawnTopologyDecision, Permission
from request import OpeningTopologyPermissionRequest, OpeningTopologyRequest


class OpeningTopologyDecision(
    PawnTopologyDecision[
        OpeningTopologyPermissionRequest,
        OpeningTopologyRequest
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a Computation transaction is permitted.

    Attributes:
        transaction_request: OpeningTopologyRequest
        permission_request: OpeningTopologyPermissionRequest
        
    Provides:

    Super Class:
        PawnTopologyDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[OpeningTopologyRequest] | None = None,
            permission_request: Optional[OpeningTopologyPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[OpeningTopologyRequest]
            permission_request: Optional[OpeningTopologyPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[OpeningTopologyRequest]:
        return cast(OpeningTopologyRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[OpeningTopologyPermissionRequest]:
        return cast(OpeningTopologyPermissionRequest, super().transaction_request)