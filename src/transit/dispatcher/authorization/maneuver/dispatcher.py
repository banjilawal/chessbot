# src/transit/dispatcher/authorization/maneuver/dispatcher.py

"""
Module: transit.dispatcher.authorization.maneuver.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ManeuverDecision
from authorization import ManeuverPermitter
from err import (
    ManeuverPermissionDispatcherException,
    ManeuverPermissionRequestNullException, ManeuverRequestNullException,
)
from request import ManeuverPermissionRequest
from transit import PermissionDispatcher
from util import LoggingLevelRouter


class ManeuverPermissionDispatcher(
    PermissionDispatcher[
        ManeuverPermissionRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute authorization jobs among ManeuverPermitter instances.

    Attributes:
        permitter: ManeuverPermitter

    Provides:
        -   def execute(candidate: Any) -> ManeuverDecision

    Super Class:
       SearchPermissionDispatcher
    """
    
    def __init__(
        self,
        permitter: Optional[ManeuverPermitter] | None = None,
    ):
        """
        Args:
             permitter: Optional[ManeuverPermitter]
        """
        super().__init__(permitter=permitter or ManeuverPermitter())
    
    @property
    def permitter(self) -> ManeuverPermitter:
        return cast(ManeuverPermitter, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ManeuverDecision:
        """
        Issue a decision about a ManeuverRequest.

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
            ManeuverDecision
        Raises:
            ManeuverPermissionDispatcherException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- HANDOFF_JOB_TO_PERMITTER_INSTANCE ---#
        decision = self.permitter.execute(candidate)
        
        # Handle the case where the permitter does not grant permission.
        if decision.request_is_denied:
            # Send the exception chain in the denial.
            return ManeuverDecision.denial(
                exception=ManeuverPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ManeuverPermissionDispatcherException.MSG,
                    err_code=ManeuverPermissionDispatcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_APPROVAL_FIELDS_FOR_NOT_NULL_CHECKS ---#
        permission_request = decision.permission_request
        transaction_request = decision.transaction_request
        
        # Handle the case where permission_request is null.
        if permission_request is None:
            # Send the exception chain in the denial.
            return ManeuverDecision.denial(
                exception=ManeuverPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ManeuverPermissionDispatcherException.MSG,
                    err_code=ManeuverPermissionDispatcherException.ERR_CODE,
                    ex=ManeuverPermissionRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=ManeuverPermissionRequestNullException.MSG,
                        err_code=ManeuverPermissionRequestNullException.ERR_CODE,
                    )
                )
            )
        # Handle the case where transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ManeuverDecision.denial(
                exception=ManeuverPermissionDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ManeuverPermissionDispatcherException.MSG,
                    err_code=ManeuverPermissionDispatcherException.ERR_CODE,
                    ex=ManeuverRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=ManeuverRequestNullException.MSG,
                        err_code=ManeuverRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- PREPARE_AND_FORWARD_THE_TRANSACTION_APPROVAL ---#
        return ManeuverDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )