# src/transit/dispatcher/authorization/computation/sequence/northwest/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.sequence.northwest.dispatcher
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
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among NorthwestSequencePermitter instances.

    Attributes:
        permitter: NorthwestSequencePermitter

    Provides:
        -   def execute(candidate: Any) -> NorthwestSequenceDecision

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
        Issue a decision about a NorthwestSequenceRequest.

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
            NorthwestSequencePermitter
        Raises:
            NorthwestPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return NorthwestSequenceDecision.denial(
                exception=NorthwestPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NorthwestPermissionDispatcherException.MSG,
                    err_code=NorthwestPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return NorthwestSequenceDecision.denial(
                exception=NorthwestPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NorthwestPermissionDispatcherException.MSG,
                    err_code=NorthwestPermissionDispatcherException.ERR_CODE,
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
            # Send the exception chain in the denial.
            return NorthwestSequenceDecision.denial(
                exception=NorthwestPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NorthwestPermissionDispatcherException.MSG,
                    err_code=NorthwestPermissionDispatcherException.ERR_CODE,
                    ex=NorthwestSequenceRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=NorthwestSequenceRequestNullException.MSG,
                        err_code=NorthwestSequenceRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return NorthwestSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )