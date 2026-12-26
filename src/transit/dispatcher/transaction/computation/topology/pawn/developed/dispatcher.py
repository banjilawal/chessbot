# src/transit/dispatcher/computation/topology/pawn/developed/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.pawn.developed.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from operation import DevelopedTopology
from request import DevelopedTopologyRequest
from transit import PawnTopologyDispatcher
from util import LoggingLevelRouter


class DevelopedTopologyDispatcher(
    PawnTopologyDispatcher[
        DevelopedTopologyRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute transaction jobs among workers

    Attributes:
        worker: DevelopedTopology

    Provides:
        -   def execute(request: DevelopedTopologyRequest) -> ComputationResult

    Super Class:
        OffsetTopologyDispatcher
    """
    
    def __init__(
        self,
        worker: Optional[DevelopedTopology] | None = None,
    ):
        """
        Args:
            worker: Optional[DevelopedTopology]
        """
        super().__init__(worker=worker or DevelopedTopology())
    
    @property
    def worker(self) -> DevelopedTopology:
        return cast(DevelopedTopology, super().worker)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: DevelopedTopologyRequest) -> ComputationResult:
        """
        Send DevelopedTopologyRequest to an available worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  Otherwise, send the success result.
        Args:
            request: DevelopedTopologyRequest
        Result:
            ComputationResult[VectorNodeTree]
        Raises:
            DevelopedTopologyDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- HANDOFF_THE_REQUEST_TO_A_WORKER ---#
        result = self.worker.execute(request)
        
        # Handle the case where the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                DevelopedTopologyDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelopedTopologyDispatcherException.MSG,
                    err_code=DevelopedTopologyDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- FORWARD_THE_WORK_PRODUCT_TO_THE_CALLER ---#
        solution = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(solution)

