# src/transit/dispatcher/authorization/computation/topology/pawn/developed/maneuver/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.topology.pawn.developed.maneuver.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any

from artifcat import PawnTopologyDecision
from authorization import DevelopedTopologyPermitter
from request import DevelopedManeuverTopologyPermissionRequest
from transit import DevelopedTopologyPermissionDispatcher
from util import LoggingLevelRouter


class DevelopedManeuverPermissionDispatcher(
    DevelopedTopologyPermissionDispatcher[DevelopedManeuverTopologyPermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between PawnTopologyPermitters then send the results
            back to clients.

    Attributes:
        permitter: DevelopedPawnTopologyPermitter

    Provides:
        -   def  execute(candidate: Any) -> PawnTopologyDecision

    Super Class:
       DevelopedTopologyPermissionDispatcher
    """
    
    def __init__(self,):
        """
        Args:
        """
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> PawnTopologyDecision:
        """
        Make a decision about a TopologyPawnTopologyRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the TopologyPawnTopologyRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            PawnTopologyDecision
        Raises:
            DevelpedManeuverTopologyPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return PawnTopologyDecision.denial(
                exception=DevelpedManeuverTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelpedManeuverTopologyPermissionDispatcherException.MSG,
                    err_code=DevelpedManeuverTopologyPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for offset processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return PawnTopologyDecision.denial(
                exception=DevelpedManeuverTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelpedManeuverTopologyPermissionDispatcherException.MSG,
                    err_code=DevelpedManeuverTopologyPermissionDispatcherException.ERR_CODE,
                    ex=PawnTopologyPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=PawnTopologyPermissionRequestNullException.MSG,
                        err_code=PawnTopologyPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return PawnTopologyDecision.denial(
                exception=DevelpedManeuverTopologyPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelpedManeuverTopologyPermissionDispatcherException.MSG,
                    err_code=DevelpedManeuverTopologyPermissionDispatcherException.ERR_CODE,
                    ex=PawnTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=PawnTopologyRequestNullException.MSG,
                        err_code=PawnTopologyRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return PawnTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )