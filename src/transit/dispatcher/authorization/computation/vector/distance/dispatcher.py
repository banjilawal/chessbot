# src/transit/dispatcher/authorization/computation/vector/distance/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.vector.distance.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import DistanceDecision
from authorization import DistancePermitter
from request import DistancePermissionRequest, DistanceRequest, EuclideanDistanceRequest
from transit import VectorPermissionDispatcher
from util import LoggingLevelRouter


class DistanceVectorComputationPermission(
    VectorPermissionDispatcher[DistancePermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between DistancePermitters then send the results
            back to clients.

    Attributes:
        permitter: DistancePermitter

    Provides:
        -   def  execute(candidate: Any) -> PushDecision

    Super Class:
        PushPermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[DistancePermitter] | None = None):
        """
        Args:
             permitter: Optional[DistancePermitter]
        """
        super().__init__(permitter=permitter or DistancePermitter())
        
    @property
    def permitter(self) -> DistancePermitter:
        return cast(DistancePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> DistanceDecision:
        """
        Make a decision about a VectorDistanceRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the VectorDistanceRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            DistanceDecision
        Raises:
            DistanceVectorComputationPermissionException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return DistanceDecision.denial(
                exception=DistanceVectorComputationPermissionException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DistanceVectorComputationPermissionException.MSG,
                    err_code=DistanceVectorComputationPermissionException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for distance processing. ---#
        permission_request = cast(DistancePermissionRequest, decision.permission_request)
        transaction_request = cast(DistanceRequest, decision.transaction_request)

        # --- Prepare and forward the transaction approval. ---#
        return DistanceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )