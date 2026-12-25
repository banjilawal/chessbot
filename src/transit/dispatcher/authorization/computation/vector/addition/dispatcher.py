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
from request import VectorAdditionPermissionRequest, VectorAdditionRequest
from transit import VectorPermissionDispatcher
from util import LoggingLevelRouter


class VectorAdditionPermissionDispatcher(
    VectorPermissionDispatcher[VectorAdditionPermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between VectorAdditionPermitters then send the results
            back to clients.

    Attributes:
        permitter: VectorAdditionPermitter

    Provides:
        -   def  execute(candidate: Any) -> PushDecision

    Super Class:
        PushPermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[VectorAdditionPermitter] | None = None):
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
        Make a decision about a VectorAdditionRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the VectorAdditionRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            VectorAdditionDecision
        Raises:
            VectorAdditionPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # Handle the case that the permitter does not grant permission.
        decision = self.permitter.execute(candidate)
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
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(VectorAdditionPermissionRequest, decision.permission_request)
        transaction_request = cast(VectorAdditionRequest, decision.transaction_request)
        
        # Handle the case where permission_request is null.
        if permission_request is None:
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

        # --- Prepare and forward the transaction approval. ---#
        return VectorAdditionDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )