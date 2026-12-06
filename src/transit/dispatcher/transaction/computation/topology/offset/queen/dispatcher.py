# src/transit/dispatcher/computation/topology/offset/knight/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.offset.knight.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from operation import KnightTopology
from request import KnightTopologyRequest
from transit import OffsetTopologyDispatcher
from util import LoggingLevelRouter



class KnightTopologyDispatcher(
    OffsetTopologyDispatcher[KnightTopologyRequest]
):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: KnightTopology
        
    Provides:
        -   def  execute(self, request: KnightTopologyRequest) -> ComputationResult

    Super Class:
        OffsetTopologyDispatcher
    """
    
    def __init__(self, worker: Optional[KnightTopology] | None = None):
        """
        Args:
            worker: Optional[KnightTopology]
        """
        super().__init__(worker=worker or KnightTopology())
        
    @property
    def worker(self) -> KnightTopology:
        return cast(KnightTopology, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: KnightTopologyRequest) -> ComputationResult:
        """
        Send KnightTopologyRequest to an available worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  Otherwise, send the success result.
        Args:
            request: KnightTopologyRequest
        Result:
            ComputationResult[VectorNodeTree]
        Raises:
            KnightTopologyDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request to a worker. ---#
        result = self.worker.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                KnightTopologyDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KnightTopologyDispatcherException.MSG,
                    err_code=KnightTopologyDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        value = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(value)
