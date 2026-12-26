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
    OffsetTopologyDispatcher[
        KnightTopologyRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute transaction jobs among workers

    Attributes:
        worker: KnightTopology
        
    Provides:
        -   def execute(request: KnightTopologyRequest) -> ComputationResult

    Super Class:
        OffsetTopologyDispatcher
    """
    
    def __init__(
        self,
        worker: Optional[KnightTopology] | None = None,
    ):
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
        
        # --- HANDOFF_THE_REQUEST_TO_A_WORKER ---#
        result = self.worker.execute(request)
        
        # Handle the case where the request is not fulfilled.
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
        # --- FORWARD_THE_WORK_PRODUCT_TO_THE_CALLER ---#
        solution = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(solution)
