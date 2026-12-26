# src/transit/dispatcher/authorization/computation/vector/addition/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.vector.addition.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import VectorAdditionDecision
from authorization import VectorAdditionPermitter
from err import (
    VectorAdditionPermissionRequestNullException,
    VectorAdditionRequestNullException,
)
from request import VectorAdditionPermissionRequest
from transit import VectorPermissionDispatcher
from util import LoggingLevelRouter


class VectorAdditionPermissionDispatcher(
    VectorPermissionDispatcher[
        VectorAdditionPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among VectorAdditionPermitter instances.

    Attributes:
        permitter: VectorAdditionPermitter

    Provides:
        -   def execute(candidate: Any) -> VectorAdditionDecision

    Super Class:
       VectorPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[VectorAdditionPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[VectorAdditionPermitter]
        """
        super().__init__(permitter=permitter or VectorAdditionPermitter())
    
    @property
    def permitter(self) -> VectorAdditionPermitter:
        return cast(VectorAdditionPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> VectorAdditionDecision:
        """
        Issue a decision about a VectorAdditionRequest.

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
            VectorAdditionDecision
        Raises:
            VectorAdditionPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return VectorAdditionDecision.denial(
                exception=VectorAdditionPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorAdditionPermissionDispatcherException.MSG,
                    err_code=VectorAdditionPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return VectorAdditionDecision.denial(
                exception=VectorAdditionPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorAdditionPermissionDispatcherException.MSG,
                    err_code=VectorAdditionPermissionDispatcherException.ERR_CODE,
                    ex=VectorAdditionPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorAdditionPermissionRequestNullException.MSG,
                        err_code=VectorAdditionPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return VectorAdditionDecision.denial(
                exception=VectorAdditionPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorAdditionPermissionDispatcherException.MSG,
                    err_code=VectorAdditionPermissionDispatcherException.ERR_CODE,
                    ex=VectorAdditionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorAdditionRequestNullException.MSG,
                        err_code=VectorAdditionRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return VectorAdditionDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )