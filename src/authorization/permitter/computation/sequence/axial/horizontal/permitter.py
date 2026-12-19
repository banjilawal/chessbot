# src/authorization/permitter/computation/sequence/axial/horizontal/permitter.py

"""
Module: authorization.permitter.computation.sequence.axial.horizontal.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import HorizontalSequenceDecision
from authorization import AxialSequencePermitter
from bootstrap import HorizontalSequenceAuthorizationLoader
from request import HorizontalSequencePermissionRequest, HorizontalSequenceRequest

from util import LoggingLevelRouter


class HorizontalSequencePermitter(
    AxialSequencePermitter[
        HorizontalSequencePermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a sequenceDecision about a SequencePermissionRequest then forward
            that sequenceDecision to a SequenceWorker.

    Attributes:
         loader: HorizontalSequenceAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> HorizontalSequenceDecision

    Super Class:
        HxialSequencePermitter[
    """
    
    def __init__(
        self,
        loader: Optional[HorizontalSequenceAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[HorizontalSequenceAuthorizationLoader]
        """
        super().__init__(loader=loader or HorizontalSequenceAuthorizationLoader())
    
    @property
    def loader(self) -> HorizontalSequenceAuthorizationLoader:
        return cast(HorizontalSequenceAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> HorizontalSequenceDecision:
        """
        Checks if a HorizontalSequencePermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a HorizontalSequence approval.
        Args:
            candidate: Any
        Returns:
           HorizontalSequenceDecision
        Raises:
            HorizontalSequencePermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- RUN_THE_BOOTSTRAPPER ---#
        bootstrap = self.loader.execute(candidate=candidate)
        
        # Handle the case that loader does not bootstrap the process.
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return HorizontalSequenceDecision.denial(
                exception=HorizontalSequencePermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=HorizontalSequencePermitterException.MSG,
                    err_code=HorizontalSequencePermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(
            HorizontalSequencePermissionRequest, 
            bootstrap.permission_request,
        )
        transaction_request = cast(HorizontalSequenceRequest,
            bootstrap.transaction_request,
        )

        # --- Forward the approval. ---#
        return HorizontalSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        