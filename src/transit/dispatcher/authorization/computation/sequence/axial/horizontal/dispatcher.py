# src/transit/dispatcher/authorization/computation/sequence/horizontal/horizontal/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.sequence.horizontal.horizontal.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import HorizontalSequenceDecision
from authorization import HorizontalSequencePermitter
from request import HorizontalSequencePermissionRequest
from transit import AxialSequencePermissionDispatcher

from util import LoggingLevelRouter


class HorizontalSequencePermissionDispatcher(
    AxialSequencePermissionDispatcher[
        HorizontalSequencePermissionRequest
    ]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between HorizontalSequencePermitters then send the results
            back to clients.

    Attributes:
        permitter: HorizontalSequencePermitter

    Provides:
        -   def  execute(candidate: Any) -> HorizontalSequenceDecision

    Super Class:
       AxialSequencePermissionDispatcher
    """
    
    def __init__(
        self, 
        permitter: Optional[HorizontalSequencePermitter] | None = None,
    ):
        """
        Args:
            permitter: Optional[HorizontalSequencePermitter]
        """
        super().__init__(permitter=permitter or HorizontalSequencePermitter())
        
    @property
    def permitter(self) -> HorizontalSequencePermitter:
        return cast(HorizontalSequencePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> HorizontalSequenceDecision:
        """
        Make a decision about a HorizontalSequenceRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the HorizontalSequenceRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            HorizontalSequenceDecision
        Raises:
            HorizontalSequencePermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalSequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalSequencePermissionDispatcherException.MSG,
                    err_code=HorizontalSequencePermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for horizontal processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            return HorizontalSequenceDecision.denial(
                exception=HorizontalSequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalSequencePermissionDispatcherException.MSG,
                    err_code=HorizontalSequencePermissionDispatcherException.ERR_CODE,
                    ex=HorizontalSequencePermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=HorizontalSequencePermissionRequestNullException.MSG,
                        err_code=HorizontalSequencePermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            return HorizontalSequenceDecision.denial(
                exception=HorizontalSequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalSequencePermissionDispatcherException.MSG,
                    err_code=HorizontalSequencePermissionDispatcherException.ERR_CODE,
                    ex=HorizontalSequenceRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=HorizontalSequenceRequestNullException.MSG,
                        err_code=HorizontalSequenceRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return HorizontalSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )