# src/transit/dispatcher/computation/topology/offset/king/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.offset.king.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from operation import KingTopology
from request import KingTopologyRequest
from transit import OffsetTopologyDispatcher
from util import LoggingLevelRouter



class KingTopologyDispatcher(
    OffsetTopologyDispatcher[KingTopologyRequest]
):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: KingTopology
        
    Provides:
        -   def  execute(self, request: KingTopologyRequest) -> ComputationResult

    Super Class:
        OffsetTopologyDispatcher
    """
    
    def __init__(self, worker: Optional[KingTopology] | None = None):
        """
        Args:
            worker: Optional[KingTopology]
        """
        super().__init__(worker=worker or KingTopology())
        
    @property
    def worker(self) -> KingTopology:
        return cast(KingTopology, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: KingTopologyRequest) -> ComputationResult:
        """
        Send KingTopologyRequest to an available worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  Otherwise, send the success result.
        Args:
            request: KingTopologyRequest
        Result:
            ComputationResult[VectorNodeTree]
        Raises:
            KingTopologyDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request to a worker. ---#
        result = self.worker.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                KingTopologyDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTopologyDispatcherException.MSG,
                    err_code=KingTopologyDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        value = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(value)
