# src/transit/dispatcher/authorization/computation/sequence/vertical/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.sequence.vertical.dispatcher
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
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among VerticalSequencePermitter instances.

    Attributes:
        permitter: VerticalSequencePermitter

    Provides:
        -   def execute(candidate: Any) -> VerticalSequenceDecision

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
        Issue a decision about a VerticalSequenceRequest.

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
            VerticalSequencePermitter
        Raises:
            VerticalPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return VerticalSequenceDecision.denial(
                exception=VerticalPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VerticalPermissionDispatcherException.MSG,
                    err_code=VerticalPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return VerticalSequenceDecision.denial(
                exception=VerticalPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VerticalPermissionDispatcherException.MSG,
                    err_code=VerticalPermissionDispatcherException.ERR_CODE,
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
            # Send the exception chain in the denial.
            return VerticalSequenceDecision.denial(
                exception=VerticalPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VerticalPermissionDispatcherException.MSG,
                    err_code=VerticalPermissionDispatcherException.ERR_CODE,
                    ex=VerticalSequenceRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VerticalSequenceRequestNullException.MSG,
                        err_code=VerticalSequenceRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return VerticalSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )