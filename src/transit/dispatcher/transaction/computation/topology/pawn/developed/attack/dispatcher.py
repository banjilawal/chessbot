# src/transit/dispatcher/computation/topology/pawn/developed/attack/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.pawn.developed.attack.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from operation import DevelopedAttackTopology
from request import DevelopedAttackTopologyRequest
from transit import DevelopedTopologyDispatcher
from util import LoggingLevelRouter



class DevelopedAttackTopologyDispatcher(
    DevelopedTopologyDispatcher[DevelopedAttackTopologyRequest]
):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: DevelopedAttackTopology
        
    Provides:
        -   def  execute(self, request: DevelopedAttackTopologyRequest) -> ComputationResult

    Super Class:
        DevelopedTopologyDispatcher
    """
    
    def __init__(self, worker: Optional[DevelopedAttackTopology] | None = None):
        """
        Args:
            worker: Optional[DevelopedAttackTopology]
        """
        super().__init__(worker=worker or DevelopedAttackTopology())
        
    @property
    def worker(self) -> DevelopedAttackTopology:
        return cast(DevelopedAttackTopology, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: DevelopedAttackTopologyRequest) -> ComputationResult:
        """
        Send DevelopedAttackTopologyRequest to an available worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  Otherwise, send the success result.
        Args:
            request: DevelopedAttackTopologyRequest
        Result:
            ComputationResult[VectorNodeTree]
        Raises:
            DevelopedAttackTopologyDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request to a worker. ---#
        result = self.worker.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                DevelopedAttackTopologyDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelopedAttackTopologyDispatcherException.MSG,
                    err_code=DevelopedAttackTopologyDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        value = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(value)
