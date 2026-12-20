# src/transit/dispatcher/authorization/computation/sequence/northeast/northeast/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.sequence.northeast.northeast.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import NortheastSequenceDecision
from authorization import NortheastSequencePermitter
from request import NortheastSequencePermissionRequest
from transit import DiagonalSequencePermissionDispatcher

from util import LoggingLevelRouter


class NortheastSequencePermissionDispatcher(
    DiagonalSequencePermissionDispatcher[
        NortheastSequencePermissionRequest
    ]
):
    """
    Role
        -   Authorization Process Flow

    Responsibilities:
        1.  Distribute jobs between NortheastSequencePermitters then send the results
            back to clients.

    Attributes:
        permitter: NortheastSequencePermitter

    Provides:
        -   def  execute(candidate: Any) -> NortheastSequenceDecision

    Super Class:
       DiagonalSequencePermissionDispatcher
    """
    
    def __init__(
        self, 
        permitter: Optional[NortheastSequencePermitter] | None = None,
    ):
        """
        Args:
            permitter: Optional[NortheastSequencePermitter]
        """
        super().__init__(permitter=permitter or NortheastSequencePermitter())
        
    @property
    def permitter(self) -> NortheastSequencePermitter:
        return cast(NortheastSequencePermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> NortheastSequenceDecision:
        """
        Make a decision about a NortheastSequenceRequest.
        
        Action:
            1.  Send an exception chain in the denial if any of the
                following occur.
                    -   The permitter issues a denial.
                    -   Either the NortheastSequenceRequest or its PermissionRequest
                        are null
            2.  Otherwise, send a grant decision.
        Args:
            candidate: Any
        Returns:
            NortheastSequenceDecision
        Raises:
            NortheastSequencePermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        decision = self.permitter.execute(candidate)
        # Handle the case that the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return NortheastSequenceDecision.denial(
                exception=NortheastSequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NortheastSequencePermissionDispatcherException.MSG,
                    err_code=NortheastSequencePermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for northeast processing. ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            return NortheastSequenceDecision.denial(
                exception=NortheastSequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NortheastSequencePermissionDispatcherException.MSG,
                    err_code=NortheastSequencePermissionDispatcherException.ERR_CODE,
                    ex=NortheastSequencePermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=NortheastSequencePermissionRequestNullException.MSG,
                        err_code=NortheastSequencePermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            return NortheastSequenceDecision.denial(
                exception=NortheastSequencePermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NortheastSequencePermissionDispatcherException.MSG,
                    err_code=NortheastSequencePermissionDispatcherException.ERR_CODE,
                    ex=NortheastSequenceRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=NortheastSequenceRequestNullException.MSG,
                        err_code=NortheastSequenceRequestNullException.ERR_CODE,
                    )
                )
            )

        # --- Prepare and forward the transaction approval. ---#
        return NortheastSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )