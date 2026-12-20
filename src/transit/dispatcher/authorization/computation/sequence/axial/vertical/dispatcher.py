# src/transit/dispatcher/authorization/computation/sequence/vertical/vertical/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.sequence.vertical.vertical.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import VerticalSequenceDecision
from authorization import VerticalSequencePermitter
from request import VerticalSequencePermissionRequest
from transit import AxialSequencePermissionDispatcher

from util import LoggingLevelRouter


class VerticalSequencePermissionDispatcher(
    AxialSequencePermissionDispatcher[
        VerticalSequencePermissionRequest
    ]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between VerticalSequencePermitters then send the results
            back to clients.

    Attributes:
        permitter: VerticalSequencePermitter

    Provides:
        -   def  execute(candidate: Any) -> VerticalSequenceDecision

    Super Class:
       AxialSequencePermissionDispatcher
    """
    
    def __init__(
        self, 
        permitter: Optional[VerticalSequencePermitter] | None = None,
    ):
        """
        Args:
            permitter: Optional[VerticalSequencePermitter]
        """
        super().__init__(permitter=permitter or VerticalSequencePermitter())
        
    @property
    def permitter(self) -> VerticalSequencePermitter:
        return cast(VerticalSequencePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> VerticalSequenceDecision:
        """
        Make a decision about a VerticalSequenceRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the VerticalSequenceRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            VerticalSequenceDecision
        Raises:
            VerticalSequencePermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return VerticalSequenceDecision.denial(
                exception=VerticalSequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VerticalSequencePermissionDispatcherException.MSG,
                    err_code=VerticalSequencePermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for vertical processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            return VerticalSequenceDecision.denial(
                exception=VerticalSequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VerticalSequencePermissionDispatcherException.MSG,
                    err_code=VerticalSequencePermissionDispatcherException.ERR_CODE,
                    ex=VerticalSequencePermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VerticalSequencePermissionRequestNullException.MSG,
                        err_code=VerticalSequencePermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            return VerticalSequenceDecision.denial(
                exception=VerticalSequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VerticalSequencePermissionDispatcherException.MSG,
                    err_code=VerticalSequencePermissionDispatcherException.ERR_CODE,
                    ex=VerticalSequenceRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VerticalSequenceRequestNullException.MSG,
                        err_code=VerticalSequenceRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return VerticalSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )