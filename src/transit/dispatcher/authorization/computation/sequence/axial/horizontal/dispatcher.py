# src/transit/dispatcher/authorization/computation/sequence/horizontal/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.sequence.horizontal.dispatcher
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
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among HorizontalSequencePermitter instances.

    Attributes:
        permitter: HorizontalSequencePermitter

    Provides:
        -   def execute(candidate: Any) -> HorizontalSequenceDecision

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
        Issue a decision about a HorizontalSequenceRequest.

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
            HorizontalSequencePermitter
        Raises:
            HorizontalPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalPermissionDispatcherException.MSG,
                    err_code=HorizontalPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalPermissionDispatcherException.MSG,
                    err_code=HorizontalPermissionDispatcherException.ERR_CODE,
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
            # Send the exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalPermissionDispatcherException.MSG,
                    err_code=HorizontalPermissionDispatcherException.ERR_CODE,
                    ex=HorizontalSequenceRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=HorizontalSequenceRequestNullException.MSG,
                        err_code=HorizontalSequenceRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return HorizontalSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )