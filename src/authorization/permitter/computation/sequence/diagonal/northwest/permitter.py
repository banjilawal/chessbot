# src/authorization/permitter/computation/sequence/northwest/permitter.py

"""
Module: authorization.permitter.computation.sequence.northwest.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import NorthwestSequenceDecision
from authorization import DiagonalSequencePermitter
from bootstrap import NorthwestSequenceAuthorizationLoader
from request import NorthwestSequencePermissionRequest, NorthwestSequenceRequest

from util import LoggingLevelRouter


class NorthwestSequencePermitter(
    DiagonalSequencePermitter[
        NorthwestSequencePermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a sequenceDecision about a SequencePermissionRequest then forward
            that sequenceDecision to a SequenceWorker.

    Attributes:
         loader: NorthwestSequenceAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> NorthwestSequenceDecision

    Super Class:
        HxialSequencePermitter[
    """
    
    def __init__(
        self,
        loader: Optional[NorthwestSequenceAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[NorthwestSequenceAuthorizationLoader]
        """
        super().__init__(loader=loader or NorthwestSequenceAuthorizationLoader())
    
    @property
    def loader(self) -> NorthwestSequenceAuthorizationLoader:
        return cast(NorthwestSequenceAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> NorthwestSequenceDecision:
        """
        Checks if a NorthwestSequencePermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a NorthwestSequence approval.
        Args:
            candidate: Any
        Returns:
           NorthwestSequenceDecision
        Raises:
            NorthwestSequencePermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- RUN_THE_BOOTSTRAPPER ---#
        bootstrap = self.loader.execute(candidate=candidate)
        
        # Handle the case that loader does not bootstrap the process.
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return NorthwestSequenceDecision.denial(
                exception=NorthwestSequencePermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NorthwestSequencePermitterException.MSG,
                    err_code=NorthwestSequencePermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(
            NorthwestSequencePermissionRequest, 
            bootstrap.permission_request,
        )
        transaction_request = cast(NorthwestSequenceRequest,
            bootstrap.transaction_request,
        )

        # --- Forward the approval. ---#
        return NorthwestSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        