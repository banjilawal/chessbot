# src/transit/dispatcher/authorization/computation/sequence//dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.sequence..dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import SequenceDecision
from authorization import SequencePermitter
from request import SequencePermissionRequest, SequenceRequestCapsule
from transit import ComputationPermissionDispatcher
from util import LoggingLevelRouter


class SequencePermissionDispatcher(
    ComputationPermissionDispatcher[SequencePermissionRequest]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between SequencePermitters then send the results
            back to clients.

    Attributes:
        permitter: SequencePermitter

    Provides:
        -   def  execute(candidate: Any) -> SequenceDecision

    Super Class:
       ComputationPermissionDispatcher
    """
    
    def __init__(self, permitter: Optional[SequencePermitter] | None = None):
        """
        Args:
             permitter: Optional[SequencePermitter]
        """
        super().__init__(permitter=permitter or SequencePermitter())
        
    @property
    def permitter(self) -> SequencePermitter:
        return cast(SequencePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> SequenceDecision:
        """
        Make a decision about a SequenceSequenceRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the SequenceSequenceRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            SequenceDecision
        Raises:
            SequencePermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return SequenceDecision.denial(
                exception=SequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequencePermissionDispatcherException.MSG,
                    err_code=SequencePermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for  processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            return SequenceDecision.denial(
                exception=SequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequencePermissionDispatcherException.MSG,
                    err_code=SequencePermissionDispatcherException.ERR_CODE,
                    ex=SequencePermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=SequencePermissionRequestNullException.MSG,
                        err_code=SequencePermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            return SequenceDecision.denial(
                exception=SequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequencePermissionDispatcherException.MSG,
                    err_code=SequencePermissionDispatcherException.ERR_CODE,
                    ex=SequenceRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=SequenceRequestNullException.MSG,
                        err_code=SequenceRequestNullException.ERR_CODE,
                    )
                )
            )
        
        # --- Prepare and forward the transaction approval. ---#
        return SequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )