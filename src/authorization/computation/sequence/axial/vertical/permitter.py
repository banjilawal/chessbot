# src/authorization/computation/sequence/axial/vertical/permitter.py

"""
Module: authorization.computation.sequence.axial.vertical.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import VerticalSequenceDecision
from authorization import AxialSequencePermitter
from bootstrap import VerticalAuthorizationLoader
from request import VerticalSequencePermissionRequest, VerticalSequenceRequest

from util import LoggingLevelRouter

class VerticalSequencePermitter(
    AxialSequencePermitter[
        VerticalSequencePermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Perform state and consistency checks on a vertical axis spanning
            VectorNodeChain computation applicant.

    Attributes:
         loader: VerticalAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> VerticalSequenceDecision

    Super Class:
        AxialSequencePermitter[
    """
    
    def __init__(
        self,
        loader: Optional[VerticalAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[VerticalAuthorizationLoader]
        """
        super().__init__(loader=loader or VerticalAuthorizationLoader())
    
    @property
    def loader(self) -> VerticalAuthorizationLoader:
        return cast(VerticalAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> VerticalSequenceDecision:
        """
        Checks if a VerticalSequencePermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a VerticalSequence approval.
        Args:
            candidate: Any
        Returns:
           VerticalSequenceDecision
        Raises:
            VerticalSequencePermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- RUN_THE_BOOTSTRAPPER ---#
        bootstrap = self.loader.execute(candidate=candidate)
        
        # Handle the case where loader does not bootstrap the process.
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return VerticalSequenceDecision.denial(
                exception=VerticalSequencePermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VerticalSequencePermitterException.MSG,
                    err_code=VerticalSequencePermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(
            VerticalSequencePermissionRequest, 
            bootstrap.permission_request,
        )
        transaction_request = cast(VerticalSequenceRequest,
            bootstrap.transaction_request,
        )

        # --- FORWARD_THE_TRANSACTION_APPROVAL ---#
        return VerticalSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        