# src/transit/dispatcher/authorization/crud/search/model/account/dispatcher.py

"""
Module: transit.dispatcher.authorization.crud.search.model.account.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import AccountSearchDecision
from authorization import AccountSearchPermitter
from err import (
    AccountSearchPermissionDispatcherException,
    AccountSearchPermissionRequestNullException, AccountSearchRequestNullException,
)
from request import AccountSearchPermissionRequest
from transit import SearchPermissionDispatcher
from util import LoggingLevelRouter


class AccountSearchPermissionDispatcher(
    SearchPermissionDispatcher[
        AccountSearchPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among AccountSearchPermitter instances.

    Attributes:
        permitter: AccountSearchPermitter

    Provides:
        -   def execute(candidate: Any) -> AccountSearchDecision

    Super Class:
       SearchPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[AccountSearchPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[AccountSearchPermitter]
        """
        super().__init__(permitter=permitter or AccountSearchPermitter())
    
    @property
    def permitter(self) -> AccountSearchPermitter:
        return cast(AccountSearchPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> AccountSearchDecision:
        """
        Issue a decision about a AccountSearchRequest.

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
            AccountSearchDecision
        Raises:
            AccountSearchPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return AccountSearchDecision.denial(
                exception=AccountSearchPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountSearchPermissionDispatcherException.MSG,
                    err_code=AccountSearchPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return AccountSearchDecision.denial(
                exception=AccountSearchPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountSearchPermissionDispatcherException.MSG,
                    err_code=AccountSearchPermissionDispatcherException.ERR_CODE,
                    ex=AccountSearchPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountSearchPermissionRequestNullException.MSG,
                        err_code=AccountSearchPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return AccountSearchDecision.denial(
                exception=AccountSearchPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountSearchPermissionDispatcherException.MSG,
                    err_code=AccountSearchPermissionDispatcherException.ERR_CODE,
                    ex=AccountSearchRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountSearchRequestNullException.MSG,
                        err_code=AccountSearchRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return AccountSearchDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )