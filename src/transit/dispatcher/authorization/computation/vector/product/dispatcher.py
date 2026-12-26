# src/transit/dispatcher/authorization/computation/vector/product/dispatcher.py

"""
Module: transit.dispatcher.authorization.computation.vector.product.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ScalarProductDecision
from authorization import ScalarProductPermitter
from err import (
    ScalarProductPermissionRequestNullException,
    ScalarProductRequestNullException,
)
from request import ScalarProductPermissionRequest
from transit import VectorPermissionDispatcher
from util import LoggingLevelRouter


class ScalarProductPermissionDispatcher(
    VectorPermissionDispatcher[
        ScalarProductPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among ScalarProductPermitter instances.

    Attributes:
        permitter: ScalarProductPermitter

    Provides:
        -   def execute(candidate: Any) -> ScalarProductDecision

    Super Class:
       VectorPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[ScalarProductPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[ScalarProductPermitter]
        """
        super().__init__(permitter=permitter or ScalarProductPermitter())
    
    @property
    def permitter(self) -> ScalarProductPermitter:
        return cast(ScalarProductPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ScalarProductDecision:
        """
        Issue a decision about a ScalarProductRequest.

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
            ScalarProductDecision
        Raises:
            ScalarProductPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return ScalarProductDecision.denial(
                exception=ScalarProductPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ScalarProductPermissionDispatcherException.MSG,
                    err_code=ScalarProductPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return ScalarProductDecision.denial(
                exception=ScalarProductPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ScalarProductPermissionDispatcherException.MSG,
                    err_code=ScalarProductPermissionDispatcherException.ERR_CODE,
                    ex=ScalarProductPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=ScalarProductPermissionRequestNullException.MSG,
                        err_code=ScalarProductPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ScalarProductDecision.denial(
                exception=ScalarProductPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ScalarProductPermissionDispatcherException.MSG,
                    err_code=ScalarProductPermissionDispatcherException.ERR_CODE,
                    ex=ScalarProductRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=ScalarProductRequestNullException.MSG,
                        err_code=ScalarProductRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return ScalarProductDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )