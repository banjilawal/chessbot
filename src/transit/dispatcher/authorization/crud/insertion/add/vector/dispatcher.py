# src/transit/dispatcher/authorization/crud/add/vector/dispatcher.py

"""
Module: transit.dispatcher.authorization.crud.add.vector.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import VectorNodeAppendDecision
from authorization import VectorNodeAppendPermitter
from request import AppendVectorNodePermissionRequest
from transit import NodeAppendPermissionDispatcher
from util import LoggingLevelRouter


class VectorNodeAppendPermissionDispatcher(
    NodeAppendPermissionDispatcher[
        AppendVectorNodePermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among VectorNodeAppendPermitter instances.

    Attributes:
        permitter: VectorNodeAppendPermitter

    Provides:
        -   def execute(candidate: Any) -> VectorNodeAppendDecision

    Super Class:
       VectorPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[VectorNodeAppendPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[VectorNodeAppendPermitter]
        """
        super().__init__(permitter=permitter or VectorNodeAppendPermitter())
    
    @property
    def permitter(self) -> VectorNodeAppendPermitter:
        return cast(VectorNodeAppendPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> VectorNodeAppendDecision:
        """
        Issue a decision about a VectorNodeAppendRequest.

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
            VectorNodeAppendDecision
        Raises:
            VectorNodeAppendPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return VectorNodeAppendDecision.denial(
                exception=VectorNodeAppendPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeAppendPermissionDispatcherException.MSG,
                    err_code=VectorNodeAppendPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return VectorNodeAppendDecision.denial(
                exception=VectorNodeAppendPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeAppendPermissionDispatcherException.MSG,
                    err_code=VectorNodeAppendPermissionDispatcherException.ERR_CODE,
                    ex=VectorNodeAppendPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNodeAppendPermissionRequestNullException.MSG,
                        err_code=VectorNodeAppendPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return VectorNodeAppendDecision.denial(
                exception=VectorNodeAppendPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeAppendPermissionDispatcherException.MSG,
                    err_code=VectorNodeAppendPermissionDispatcherException.ERR_CODE,
                    ex=VectorNodeAppendRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNodeAppendRequestNullException.MSG,
                        err_code=VectorNodeAppendRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return VectorNodeAppendDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )