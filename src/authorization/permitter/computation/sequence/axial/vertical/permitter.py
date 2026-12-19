# src/authorization/permitter/computation/sequence/vertical/permitter.py

"""
Module: authorization.permitter.computation.sequence.vertical.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import VerticalSequenceDecision
from authorization import AxialSequencePermitter
from bootstrap import VerticalSequenceAuthorizationLoader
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
        1.  Issue a sequenceDecision about a SequencePermissionRequest then forward
            that sequenceDecision to a SequenceWorker.

    Attributes:
         loader: VerticalSequenceAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> VerticalSequenceDecision

    Super Class:
        HxialSequencePermitter[
    """
    
    def __init__(
        self,
        loader: Optional[VerticalSequenceAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[VerticalSequenceAuthorizationLoader]
        """
        super().__init__(loader=loader or VerticalSequenceAuthorizationLoader())
    
    @property
    def loader(self) -> VerticalSequenceAuthorizationLoader:
        return cast(VerticalSequenceAuthorizationLoader, super().loader)
    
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
        
        # Handle the case that loader does not bootstrap the process.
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

        # --- Forward the approval. ---#
        return VerticalSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        