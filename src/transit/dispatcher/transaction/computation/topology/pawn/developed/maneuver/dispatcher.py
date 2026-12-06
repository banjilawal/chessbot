# src/transit/dispatcher/computation/topology/pawn/developed/maneuver/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.pawn.developed.maneuver.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from operation import DevelopedManeuverTopology
from request import DevelopedManeuverTopologyRequest
from transit import DevelopedTopologyDispatcher
from util import LoggingLevelRouter



class DevelopedManeuverTopologyDispatcher(
    DevelopedTopologyDispatcher[DevelopedManeuverTopologyRequest]
):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: DevelopedManeuverTopology
        
    Provides:
        -   def  execute(self, request: DevelopedManeuverTopologyRequest) -> ComputationResult

    Super Class:
        DevelopedTopologyDispatcher
    """
    
    def __init__(self, worker: Optional[DevelopedManeuverTopology] | None = None):
        """
        Args:
            worker: Optional[DevelopedManeuverTopology]
        """
        super().__init__(worker=worker or DevelopedManeuverTopology())
        
    @property
    def worker(self) -> DevelopedManeuverTopology:
        return cast(DevelopedManeuverTopology, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: DevelopedManeuverTopologyRequest) -> ComputationResult:
        """
        Send DevelopedManeuverTopologyRequest to an available worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  Otherwise, send the success result.
        Args:
            request: DevelopedManeuverTopologyRequest
        Result:
            ComputationResult[VectorNodeTree]
        Raises:
            DevelopedManeuverTopologyDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request to a worker. ---#
        result = self.worker.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                DevelopedManeuverTopologyDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelopedManeuverTopologyDispatcherException.MSG,
                    err_code=DevelopedManeuverTopologyDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        value = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(value)
