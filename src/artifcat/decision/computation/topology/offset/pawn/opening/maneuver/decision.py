# src/artifact/decision/computation/topology/offset/pawn/opening/maneuver/decision.py

"""
Module: artifact.decision.computation.topology.offset.pawn.opening.maneuver.decision
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import OpeningPawnTopologyDecision, Permission
from request import OpeningManeuverTopologyPermissionRequest, OpeningManeuverTopologyRequest


class OpeningManeuverTopologyDecision(
    OpeningPawnTopologyDecision[
        OpeningManeuverTopologyPermissionRequest,
        OpeningManeuverTopologyRequest,
    ]
):
    """
    Role:
        - Permission Reporting

    Responsibilities:
        1.  Report if  an OpeningPawnManeuverTopology transaction is permitted.

    Attributes:
        permission: Permission
        exception: Optional[Exception]
        transaction_request: Optional[OpeningManeuverTopologyRequest]
        permission_request: Optional[OpeningManeuverTopologyPermissionRequest]
        
    Provides:

    Super Class:
        OpeningPawnTopologyDecision
    """
    
    def __init__(
            self,
            permission: Permission,
            exception: Optional[Exception] | None = None,
            transaction_request: Optional[OpeningManeuverTopologyRequest] | None = None,
            permission_request: Optional[OpeningManeuverTopologyPermissionRequest] | None = None,
    ):
        """
        Args:
            permission: Permission
            exception: Optional[Exception]
            transaction_request: Optional[OpeningManeuverTopologyRequest]
            permission_request: Optional[OpeningManeuverTopologyPermissionRequest]
        """
        super().__init__(
            exception=exception,
            permission=permission,
            permission_request=permission_request,
            transaction_request=transaction_request,
        )
    
    @property
    def transaction_request(self) -> Optional[OpeningManeuverTopologyRequest]:
        return cast(OpeningManeuverTopologyRequest, super().transaction_request)
    
    @property
    def permission_request(self) -> Optional[OpeningManeuverTopologyPermissionRequest]:
        return cast(OpeningManeuverTopologyPermissionRequest, super().permission_request)