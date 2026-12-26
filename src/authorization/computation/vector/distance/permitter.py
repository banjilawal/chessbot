# src/authorization/computation/vector/distance/permitter.py

"""
Module: authorization.computation.vector.distance.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, cast

from artifcat import DistanceDecision
from authorization import VectorPermitter
from bootstrap import DistanceAuthorizationLoader
from request import DistancePermissionRequest, DistanceRequest
from util import LoggingLevelRouter


class DistancePermitter(
    VectorPermitter[
        DistancePermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Perform state and consistency checks on a distance computation
            applicant.

    Attributes:
        loader: DistanceAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> ScalarDecision

    Super Class:
        VectorPermitter
    """
    
    def __init__(self, loader: DistanceAuthorizationLoader):
        """
        Args:
            loader: DistanceAuthorizationLoader
        """
        super().__init__(loader=loader)
    
    @property
    def loader(self) -> DistanceAuthorizationLoader:
        return cast(DistanceAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> DistanceDecision:
        """
        Checks if a DistancePermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a Distance approval.
        Args:
            candidate: Any
        Returns:
           DistanceDecision
        Raises:
            DistancePermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where loader does not bootstrap the process.
        bootstrap = self.loader.execute(candidate=candidate)
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return DistanceDecision.denial(
                exception=DistancePermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DistancePermitterException.MSG,
                    err_code=DistancePermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Extract the transaction_request for processing. ---#
        permission_request = cast(
            DistancePermissionRequest,
            bootstrap.permission_request,
        )
        transaction_request = cast(
            DistanceRequest,
            bootstrap.transaction_request,
        )
        # --- FORWARD_THE_TRANSACTION_APPROVAL ---#
        return DistanceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        