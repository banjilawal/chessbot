# src/transit/dispatcher/authorization/computation/tree/pawn/developed/maneuver/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.tree.pawn.developed.maneuver.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any

from artifcat import PawnTreeDecision
from authorization import DevelopedTreePermitter
from request import DevelopedManeuverTreePermissionRequest
from transit import DevelopedTreePermissionDispatcher
from util import LoggingLevelRouter


class DevelopedManeuverPermissionDispatcher(
    DevelopedTreePermissionDispatcher[DevelopedManeuverTreePermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between PawnTreePermitters then send the results
            back to clients.

    Attributes:
        permitter: DevelopedPawnTreePermitter

    Provides:
        -   def  execute(candidate: Any) -> PawnTreeDecision

    Super Class:
       DevelopedTreePermissionDispatcher
    """
    
    def __init__(self,):
        """
        Args:
        """
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> PawnTreeDecision:
        """
        Make a decision about a TreePawnTreeRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the TreePawnTreeRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            PawnTreeDecision
        Raises:
            DevelpedManeuverTreePermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return PawnTreeDecision.denial(
                exception=DevelpedManeuverTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelpedManeuverTreePermissionDispatcherException.MSG,
                    err_code=DevelpedManeuverTreePermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for offset processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return PawnTreeDecision.denial(
                exception=DevelpedManeuverTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelpedManeuverTreePermissionDispatcherException.MSG,
                    err_code=DevelpedManeuverTreePermissionDispatcherException.ERR_CODE,
                    ex=PawnTreePermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=PawnTreePermissionRequestNullException.MSG,
                        err_code=PawnTreePermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return PawnTreeDecision.denial(
                exception=DevelpedManeuverTreePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelpedManeuverTreePermissionDispatcherException.MSG,
                    err_code=DevelpedManeuverTreePermissionDispatcherException.ERR_CODE,
                    ex=PawnTreeRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=PawnTreeRequestNullException.MSG,
                        err_code=PawnTreeRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return PawnTreeDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )