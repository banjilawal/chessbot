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
from err import (
    DistancePermissionRequestNullException,
    DistanceRequestNullException,
)
from request import DistancePermissionRequest
from transit import VectorPermissionDispatcher
from util import LoggingLevelRouter


class DistancePermissionDispatcher(
    VectorPermissionDispatcher[
        DistancePermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among DistancePermitter instances.

    Attributes:
        permitter: DistancePermitter

    Provides:
        -   def execute(candidate: Any) -> DistanceDecision

    Super Class:
       VectorPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[DistancePermitter] | None = None,
    ):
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
        Issue a decision about a DistanceRequest.

        Action:
            1.  Send an exception chain in the denial if either.
                -   The permitter issues a denial.
                -   An approval decision contains either
                    -   A null permission_request.
                    -   A null transaction_request.
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            DistanceDecision
        Raises:
            DistancePermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return DistanceDecision.denial(
                exception=DistancePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DistancePermissionDispatcherException.MSG,
                    err_code=DistancePermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return DistanceDecision.denial(
                exception=DistancePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DistancePermissionDispatcherException.MSG,
                    err_code=DistancePermissionDispatcherException.ERR_CODE,
                    ex=DistancePermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=DistancePermissionRequestNullException.MSG,
                        err_code=DistancePermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return DistanceDecision.denial(
                exception=DistancePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DistancePermissionDispatcherException.MSG,
                    err_code=DistancePermissionDispatcherException.ERR_CODE,
                    ex=DistanceRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=DistanceRequestNullException.MSG,
                        err_code=DistanceRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return DistanceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )