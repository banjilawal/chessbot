# src/transit/dispatcher/authorization/promotion/dispatcher.py

"""
Module: transit.dispatcher.authorization.promotion.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import PromotionDecision
from authorization import PromotionPermitter
from err import (
    PromotionPermissionDispatcherException,
    PromotionPermissionRequestNullException, PromotionRequestNullException,
)
from request import PromotionPermissionRequest
from transit import PermissionDispatcher
from util import LoggingLevelRouter


class PromotionPermissionDispatcher(
    PermissionDispatcher[
        PromotionPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among PromotionPermitter instances.

    Attributes:
        permitter: PromotionPermitter

    Provides:
        -   def execute(candidate: Any) -> PromotionDecision

    Super Class:
       SearchPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[PromotionPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[PromotionPermitter]
        """
        super().__init__(permitter=permitter or PromotionPermitter())
    
    @property
    def permitter(self) -> PromotionPermitter:
        return cast(PromotionPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> PromotionDecision:
        """
        Issue a decision about a PromotionRequest.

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
            PromotionDecision
        Raises:
            PromotionPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return PromotionDecision.denial(
                exception=PromotionPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PromotionPermissionDispatcherException.MSG,
                    err_code=PromotionPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return PromotionDecision.denial(
                exception=PromotionPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PromotionPermissionDispatcherException.MSG,
                    err_code=PromotionPermissionDispatcherException.ERR_CODE,
                    ex=PromotionPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=PromotionPermissionRequestNullException.MSG,
                        err_code=PromotionPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return PromotionDecision.denial(
                exception=PromotionPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PromotionPermissionDispatcherException.MSG,
                    err_code=PromotionPermissionDispatcherException.ERR_CODE,
                    ex=PromotionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=PromotionRequestNullException.MSG,
                        err_code=PromotionRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return PromotionDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )