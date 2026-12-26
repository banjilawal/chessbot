# src/transit/dispatcher/computation/topology/traversal/queen/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.traversal.queen.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from operation import QueenTopology
from request import QueenTopologyRequest
from transit import TraversalTopologyDispatcher
from util import LoggingLevelRouter


class QueenTopologyDispatcher(
    TraversalTopologyDispatcher[QueenTopologyRequest]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute transaction jobs among workers

    Attributes:
        worker: QueenTopology
        
    Provides:
        -   def execute(request: QueenTopologyRequest) -> ComputationResult

    Super Class:
        TraversalTopologyDispatcher
    """
    
    def __init__(
        self,
        worker: Optional[QueenTopology] | None = None,
    ):
        """
        Args:
            worker: Optional[QueenTopology]
        """
        super().__init__(worker=worker or QueenTopology())
        
    @property
    def worker(self) -> QueenTopology:
        return cast(QueenTopology, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: QueenTopologyRequest) -> ComputationResult:
        """
        Send QueenTopologyRequest to an available worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  Otherwise, send the success result.
        Args:
            request: QueenTopologyRequest
        Result:
            ComputationResult[VectorNodeTree]
        Raises:
            QueenTopologyDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- HANDOFF_THE_REQUEST_TO_A_WORKER ---#
        result = self.worker.execute(request)
        
        # Handle the case where the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                QueenTopologyDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QueenTopologyDispatcherException.MSG,
                    err_code=QueenTopologyDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- FORWARD_THE_WORK_PRODUCT_TO_THE_CALLER ---#
        solution = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(solution)
