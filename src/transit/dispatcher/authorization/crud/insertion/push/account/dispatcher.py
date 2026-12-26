# src/transit/dispatcher/authorization/crud/push/account/dispatcher.py

"""
Module: transit.dispatcher.authorization.crud.push.account.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import AccountPushDecision
from authorization import AccountPushPermitter
from err import (
    AccountPushPermissionDispatcherException,
    AccountPushPermissionRequestNullException, AccountPushRequestNullException,
)
from request import AccountPushPermissionRequest
from transit import PushPermissionDispatcher
from util import LoggingLevelRouter


class AccountPushPermissionDispatcher(
    PushPermissionDispatcher[
        AccountPushPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among AccountPushPermitter instances.

    Attributes:
        permitter: AccountPushPermitter

    Provides:
        -   def execute(candidate: Any) -> AccountPushDecision

    Super Class:
       PushPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[AccountPushPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[AccountPushPermitter]
        """
        super().__init__(permitter=permitter or AccountPushPermitter())
    
    @property
    def permitter(self) -> AccountPushPermitter:
        return cast(AccountPushPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> AccountPushDecision:
        """
        Issue a decision about a AccountPushRequest.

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
            AccountPushDecision
        Raises:
            AccountPushPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return AccountPushDecision.denial(
                exception=AccountPushPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountPushPermissionDispatcherException.MSG,
                    err_code=AccountPushPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return AccountPushDecision.denial(
                exception=AccountPushPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountPushPermissionDispatcherException.MSG,
                    err_code=AccountPushPermissionDispatcherException.ERR_CODE,
                    ex=AccountPushPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountPushPermissionRequestNullException.MSG,
                        err_code=AccountPushPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return AccountPushDecision.denial(
                exception=AccountPushPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountPushPermissionDispatcherException.MSG,
                    err_code=AccountPushPermissionDispatcherException.ERR_CODE,
                    ex=AccountPushRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountPushRequestNullException.MSG,
                        err_code=AccountPushRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return AccountPushDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )