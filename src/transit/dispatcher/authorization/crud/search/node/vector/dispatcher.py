# src/transit/dispatcher/authorization/crud/search/node/vector/dispatcher.py

"""
Module: transit.dispatcher.authorization.crud.search.node.vector.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import VectorSearchDecision
from authorization import VectorSearchPermitter
from err import (
    VectorSearchPermissionDispatcherException,
    VectorSearchPermissionRequestNullException, VectorSearchRequestNullException,
)
from request import VectorSearchPermissionRequest
from transit import SearchPermissionDispatcher
from util import LoggingLevelRouter


class VectorSearchPermissionDispatcher(
    SearchPermissionDispatcher[
        VectorSearchPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among VectorSearchPermitter instances.

    Attributes:
        permitter: VectorSearchPermitter

    Provides:
        -   def execute(candidate: Any) -> VectorSearchDecision

    Super Class:
       SearchPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[VectorSearchPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[VectorSearchPermitter]
        """
        super().__init__(permitter=permitter or VectorSearchPermitter())
    
    @property
    def permitter(self) -> VectorSearchPermitter:
        return cast(VectorSearchPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> VectorSearchDecision:
        """
        Issue a decision about a VectorSearchRequest.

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
            VectorSearchDecision
        Raises:
            VectorSearchPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return VectorSearchDecision.denial(
                exception=VectorSearchPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorSearchPermissionDispatcherException.MSG,
                    err_code=VectorSearchPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return VectorSearchDecision.denial(
                exception=VectorSearchPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorSearchPermissionDispatcherException.MSG,
                    err_code=VectorSearchPermissionDispatcherException.ERR_CODE,
                    ex=VectorSearchPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorSearchPermissionRequestNullException.MSG,
                        err_code=VectorSearchPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return VectorSearchDecision.denial(
                exception=VectorSearchPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorSearchPermissionDispatcherException.MSG,
                    err_code=VectorSearchPermissionDispatcherException.ERR_CODE,
                    ex=VectorSearchRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorSearchRequestNullException.MSG,
                        err_code=VectorSearchRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return VectorSearchDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )