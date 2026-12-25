# src/authorization/permitter/computation/topology/offset/king/permitter.py

"""
Module: authorization.permitter.computation.topology.offset.king.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import KingTopologyDecision
from authorization import OffsetTopologyPermitter
from bootstrap import KingTopologyAuthorizationLoader
from request import KingTopologyPermissionRequest, KingTopologyRequest

from util import LoggingLevelRouter


class KingTopologyPermitter(
    OffsetTopologyPermitter[
        KingTopologyPermissionRequest
    ]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a topologyDecision about a TopologyPermissionRequest then forward
            that topologyDecision to a TopologyWorker.

    Attributes:
         loader: KingTopologyAuthorizationLoader

    Provides:
        -   def execute(candidate: Any) -> KingTopologyDecision

    Super Class:
        OffsetTopologyPermitter
    """
    
    def __init__(
        self,
        loader: Optional[KingTopologyAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[KingTopologyAuthorizationLoader]
        """
        super().__init__(loader=loader or KingTopologyAuthorizationLoader())
    
    @property
    def loader(self) -> KingTopologyAuthorizationLoader:
        return cast(KingTopologyAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> KingTopologyDecision:
        """
        Checks if a KingTopologyPermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a KingTopology approval.
        Args:
            candidate: Any
        Returns:
           KingTopologyDecision
        Raises:
            KingTopologyPermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- RUN_THE_BOOTSTRAPPER ---#
        bootstrap = self.loader.execute(candidate=candidate)
        
        # Handle the case that loader does not bootstrap the process.
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return KingTopologyDecision.denial(
                exception=KingTopologyPermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTopologyPermitterException.MSG,
                    err_code=KingTopologyPermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_request = cast(
            KingTopologyPermissionRequest, 
            bootstrap.permission_request,
        )
        transaction_request = cast(KingTopologyRequest,
            bootstrap.transaction_request,
        )

        # --- Forward the approval. ---#
        return KingTopologyDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        