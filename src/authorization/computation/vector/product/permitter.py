# src/authorization/computation/vector/product/permitter.py

"""
Module: authorization.computation.vector.product.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ScalarProductDecision
from authorization import VectorPermitter
from bootstrap import ScalarProductAuthorizationLoader
from request import ScalarProductPermissionRequest, ScalarProductRequest
from util import LoggingLevelRouter


class ScalarProductPermitter(
    VectorPermitter[
        ScalarProductPermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Perform state and consistency checks on a scalar multiplication
            applicant.

    Attributes:
        loader: ComputationAuthorizationLoader[T]

    Provides:
        -   def execute(candidate: Any) -> ScalarDecision

    Super Class:
        VectorPermitter
    """
    
    def __init__(
        self,
        loader: Optional[ScalarProductAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: ScalarProductAuthorizationLoader
        """
        super().__init__(loader=loader or ScalarProductAuthorizationLoader())
    
    @property
    def loader(self) -> ScalarProductAuthorizationLoader:
        return cast(ScalarProductAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ScalarProductDecision:
        """
        Checks if a ScalarProductPermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a ScalarProduct approval.
        Args:
            candidate: Any
        Returns:
           ScalarProductDecision
        Raises:
            ScalarProductPermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where loader does not bootstrap the process.
        bootstrap = self.loader.execute(candidate=candidate)
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return ScalarProductDecision.denial(
                exception=ScalarProductPermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ScalarProductPermitterException.MSG,
                    err_code=ScalarProductPermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Extract the transaction_request for processing. ---#
        permission_request = cast(
            ScalarProductPermissionRequest,
            bootstrap.permission_request,
        )
        transaction_request = cast(
            ScalarProductRequest,
            bootstrap.transaction_request,
        )

        # --- FORWARD_THE_TRANSACTION_APPROVAL ---#
        return ScalarProductDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        