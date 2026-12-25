# src/authorization/permitter/computation/topology/offset/knight/permitter.py

"""
Module: authorization.permitter.computation.topology.offset.knight.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import KnightTopologyDecision
from authorization import OffsetTopologyPermitter
from bootstrap import KnightTopologyAuthorizationLoader
from request import KnightTopologyPermissionRequest, KnightTopologyRequest

from util import LoggingLevelRouter


class KnightTopologyPermitter(
    OffsetTopologyPermitter[
        KnightTopologyPermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a topologyDecision about a TopologyPermissionRequest then forward
            that topologyDecision to a TopologyWorker.

    Attributes:
         loader: KnightTopologyAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> KnightTopologyDecision

    Super Class:
        OffsetTopologyPermitter
    """
    
    def __init__(
        self,
        loader: Optional[KnightTopologyAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[KnightTopologyAuthorizationLoader]
        """
        super().__init__(loader=loader or KnightTopologyAuthorizationLoader())
    
    @property
    def loader(self) -> KnightTopologyAuthorizationLoader:
        return cast(KnightTopologyAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> KnightTopologyDecision:
        """
        Checks if a KnightTopologyPermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a KnightTopology approval.
        Args:
            candidate: Any
        Returns:
           KnightTopologyDecision
        Raises:
            KnightTopologyPermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- RUN_THE_BOOTSTRAPPER ---#
        bootstrap = self.loader.execute(candidate=candidate)
        
        # Handle the case that loader does not bootstrap the process.
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return KnightTopologyDecision.denial(
                exception=KnightTopologyPermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KnightTopologyPermitterException.MSG,
                    err_code=KnightTopologyPermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(
            KnightTopologyPermissionRequest, 
            bootstrap.permission_request,
        )
        transaction_request = cast(KnightTopologyRequest,
            bootstrap.transaction_request,
        )

        # --- Forward the approval. ---#
        return KnightTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        