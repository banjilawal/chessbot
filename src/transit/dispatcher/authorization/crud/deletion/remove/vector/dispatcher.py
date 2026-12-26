# src/transit/dispatcher/authorization/crud/remove/vector/dispatcher.py

"""
Module: transit.dispatcher.authorization.crud.remove.vector.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import VectorNodeRemovalDecision
from authorization import VectorNodeRemovalPermitter
from request import VectorNodeRemovalPermissionRequest
from transit import NodeRemovalPermissionDispatcher
from util import LoggingLevelRouter


class VectorNodeRemovalPermissionDispatcher(
    NodeRemovalPermissionDispatcher[
        VectorNodeRemovalPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among VectorNodeRemovalPermitter instances.

    Attributes:
        permitter: VectorNodeRemovalPermitter

    Provides:
        -   def execute(candidate: Any) -> VectorNodeRemovalDecision

    Super Class:
       VectorPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[VectorNodeRemovalPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[VectorNodeRemovalPermitter]
        """
        super().__init__(permitter=permitter or VectorNodeRemovalPermitter())
    
    @property
    def permitter(self) -> VectorNodeRemovalPermitter:
        return cast(VectorNodeRemovalPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> VectorNodeRemovalDecision:
        """
        Issue a decision about a VectorNodeRemovalRequest.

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
            VectorNodeRemovalDecision
        Raises:
            VectorNodeRemovalPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return VectorNodeRemovalDecision.denial(
                exception=VectorNodeRemovalPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeRemovalPermissionDispatcherException.MSG,
                    err_code=VectorNodeRemovalPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return VectorNodeRemovalDecision.denial(
                exception=VectorNodeRemovalPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeRemovalPermissionDispatcherException.MSG,
                    err_code=VectorNodeRemovalPermissionDispatcherException.ERR_CODE,
                    ex=VectorNodeRemovalPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNodeRemovalPermissionRequestNullException.MSG,
                        err_code=VectorNodeRemovalPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return VectorNodeRemovalDecision.denial(
                exception=VectorNodeRemovalPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeRemovalPermissionDispatcherException.MSG,
                    err_code=VectorNodeRemovalPermissionDispatcherException.ERR_CODE,
                    ex=VectorNodeRemovalRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNodeRemovalRequestNullException.MSG,
                        err_code=VectorNodeRemovalRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return VectorNodeRemovalDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )