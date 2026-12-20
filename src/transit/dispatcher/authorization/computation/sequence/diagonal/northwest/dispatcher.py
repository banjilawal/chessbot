# src/transit/dispatcher/authorization/computation/sequence/northwest/northwest/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.sequence.northwest.northwest.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import NorthwestSequenceDecision
from authorization import NorthwestSequencePermitter
from request import NorthwestSequencePermissionRequest
from transit import DiagonalSequencePermissionDispatcher

from util import LoggingLevelRouter


class NorthwestSequencePermissionDispatcher(
    DiagonalSequencePermissionDispatcher[
        NorthwestSequencePermissionRequest
    ]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between NorthwestSequencePermitters then send the results
            back to clients.

    Attributes:
        permitter: NorthwestSequencePermitter

    Provides:
        -   def  execute(candidate: Any) -> NorthwestSequenceDecision

    Super Class:
       DiagonalSequencePermissionDispatcher
    """
    
    def __init__(
        self, 
        permitter: Optional[NorthwestSequencePermitter] | None = None,
    ):
        """
        Args:
            permitter: Optional[NorthwestSequencePermitter]
        """
        super().__init__(permitter=permitter or NorthwestSequencePermitter())
        
    @property
    def permitter(self) -> NorthwestSequencePermitter:
        return cast(NorthwestSequencePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> NorthwestSequenceDecision:
        """
        Make a decision about a NorthwestSequenceRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the NorthwestSequenceRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            NorthwestSequenceDecision
        Raises:
            NorthwestSequencePermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return NorthwestSequenceDecision.denial(
                exception=NorthwestSequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NorthwestSequencePermissionDispatcherException.MSG,
                    err_code=NorthwestSequencePermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for northwest processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            return NorthwestSequenceDecision.denial(
                exception=NorthwestSequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NorthwestSequencePermissionDispatcherException.MSG,
                    err_code=NorthwestSequencePermissionDispatcherException.ERR_CODE,
                    ex=NorthwestSequencePermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=NorthwestSequencePermissionRequestNullException.MSG,
                        err_code=NorthwestSequencePermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            return NorthwestSequenceDecision.denial(
                exception=NorthwestSequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NorthwestSequencePermissionDispatcherException.MSG,
                    err_code=NorthwestSequencePermissionDispatcherException.ERR_CODE,
                    ex=NorthwestSequenceRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=NorthwestSequenceRequestNullException.MSG,
                        err_code=NorthwestSequenceRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return NorthwestSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )