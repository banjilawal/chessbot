# src/bootstrap/authorization/attack/loader.py

"""
Module: bootstrap.authorization.attack.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from artifcat import AttackDecision
from bootstrap import AuthorizationLoader
from err import AttackAuthorizationLoaderException, AttackPermissionRequestNullException
from request import AttackPermissionRequest
from util import LoggingLevelRouter


class AttackAuthorizationLoader(
    AuthorizationLoader[
        AttackPermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Run validation checks on an attack applicant and its fields.

    Attributes:

    Provides:
        -   def execute(request: AttackPermissionRequest) -> AttackDecision

    Super Class:
        AuthorizationLoader
    """
    def __init__(self):
        """Args:"""
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(self, target: AttackPermissionRequest) -> AttackDecision:
        """
        Checks if the request is null or the wrong type

        Action:
            1.  Send an exception chain in the Decision denial if either;
                    -   the request is null.
                    -   not a AttackPermissionRequest.
            2.  Otherwise, send an approval.
        Args:
            target: AttackPermissionRequest
        Returns:
           AttackDecision
        Raises:
            AttackAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where request gets flagged.
        priming = self.priming_validator.execute(
            candidate=target,
            target_model=AttackPermissionRequest,
            null_exception=AttackPermissionRequestNullException(),
        )
        # Send an exception chain in the denial.
        if priming.is_failure:
            return AttackDecision.denial(
                exception=AttackAuthorizationLoaderException(
                   cls_mthd=method,
                   cls_name=self.__class__.__name__,
                   msg=AttackAuthorizationLoaderException.MSG,
                   err_code=AttackAuthorizationLoaderException.ERR_CODE,
                   ex=priming.exception,
                )
            )
        permission_request = cast(AttackPermissionRequest, priming.payload)
        # # --- Prepare an approval from the completed chain. ---#
        # permission_request = AttackPermissionRequest(
        #     id=approved_request.id,
        #     authorization_applicant=approved_request,
        # )
        # # --- FORWARD_THE_TRANSACTION_APPROVAL ---#
        # return AttackDecision.grant(
        #     approval
        # )