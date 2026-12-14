# src/transit/dispatcher/computation/topology/pawn/opening/maneuver/dispatcher.py

"""
Module: transit.dispatcher.computation.topology.pawn.opening.maneuver.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from operation import OpeningManeuverTopology
from request import OpeningManeuverTopologyRequest
from transit import OpeningTopologyDispatcher
from util import LoggingLevelRouter



class OpeningManeuverTopologyDispatcher(
    OpeningTopologyDispatcher[OpeningManeuverTopologyRequest]
):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: OpeningManeuverTopology
        
    Provides:
        -   def  execute(self, request: OpeningManeuverTopologyRequest) -> ComputationResult

    Super Class:
        OpeningTopologyDispatcher
    """
    
    def __init__(self, worker: Optional[OpeningManeuverTopology] | None = None):
        """
        Args:
            worker: Optional[OpeningManeuverTopology]
        """
        super().__init__(worker=worker or OpeningManeuverTopology())
        
    @property
    def worker(self) -> OpeningManeuverTopology:
        return cast(OpeningManeuverTopology, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: OpeningManeuverTopologyRequest) -> ComputationResult:
        """
        Send OpeningManeuverTopologyRequest to an available worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  Otherwise, send the success result.
        Args:
            request: OpeningManeuverTopologyRequest
        Result:
            ComputationResult[VectorNodeTree]
        Raises:
            OpeningManeuverTopologyDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request to a worker. ---#
        result = self.worker.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                OpeningManeuverTopologyDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OpeningManeuverTopologyDispatcherException.MSG,
                    err_code=OpeningManeuverTopologyDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        value = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(value)
