# src/authorization/computation/topology/pawn/opening/permitter.py

"""
Module: authorization.computation.topology.pawn.opening.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import OpeningTopologyDecision
from authorization import PawnTopologyPermitter
from bootstrap import OpeningTopologyAuthorizationLoader
from request import OpeningTopologyPermissionRequest, OpeningTopologyRequest
from util import LoggingLevelRouter


class OpeningTopologyPermitter(
    PawnTopologyPermitter[
        OpeningTopologyPermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Perform state and consistency checks on a computation applicant for
            VectorNodeTree corresponding to an opening Pawn offset.

    Attributes:
         loader: OpeningTopologyAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> OpeningTopologyDecision

    Super Class:
        OffsetTopologyPermitter
    """
    
    def __init__(
        self,
        loader: Optional[OpeningTopologyAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[OpeningTopologyAuthorizationLoader]
        """
        super().__init__(loader=loader or OpeningTopologyAuthorizationLoader())
    
    @property
    def loader(self) -> OpeningTopologyAuthorizationLoader:
        return cast(OpeningTopologyAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> OpeningTopologyDecision:
        """
        Checks if a OpeningTopologyPermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a OpeningTopology approval.
        Args:
            candidate: Any
        Returns:
           OpeningTopologyDecision
        Raises:
            OpeningTopologyPermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- RUN_THE_BOOTSTRAPPER ---#
        bootstrap = self.loader.execute(candidate=candidate)
        
        # Handle the case where loader does not bootstrap the process.
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return OpeningTopologyDecision.denial(
                exception=OpeningTopologyPermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OpeningTopologyPermitterException.MSG,
                    err_code=OpeningTopologyPermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(
            OpeningTopologyPermissionRequest, 
            bootstrap.permission_request,
        )
        transaction_request = cast(OpeningTopologyRequest,
            bootstrap.transaction_request,
        )

        # --- FORWARD_THE_TRANSACTION_APPROVAL ---#
        return OpeningTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        