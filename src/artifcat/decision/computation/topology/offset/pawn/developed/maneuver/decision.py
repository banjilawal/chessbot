# src/artifact/decision/computation/topology/offset/pawn/developed/maneuver/decision.py

"""
Module: artifact.decision.computation.topology.offset.pawn.developed.maneuver.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import DevelopedPawnTopologyDecision, Permission
from request import DevelopedManeuverTopologyPermissionRequest, DevelopedManeuverTopologyRequest


class DevelopedManeuverTopologyDecision(
    DevelopedPawnTopologyDecision[
        DevelopedManeuverTopologyPermissionRequest,
        DevelopedManeuverTopologyRequest,
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if a DevelopedPawnDevelopedManeuverTopology transaction is permitted.

    Attributes:
        permission: Permission
        exception: Optional[Exception]
        transaction_request: Optional[DevelopedManeuverTopologyRequest]
        permission_request: Optional[DevelopedManeuverTopologyPermissionRequest]
        
    Provides:

    Super Class:
        DevelopedPawnTopologyDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[DevelopedManeuverTopologyRequest] | None = None,
            permission_request: Optional[DevelopedManeuverTopologyPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[DevelopedManeuverTopologyRequest]
            permission_request: Optional[DevelopedManeuverTopologyPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[DevelopedManeuverTopologyRequest]:
        return cast(DevelopedManeuverTopologyRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[DevelopedManeuverTopologyPermissionRequest]:
        return cast(DevelopedManeuverTopologyPermissionRequest, super().permission_request)
