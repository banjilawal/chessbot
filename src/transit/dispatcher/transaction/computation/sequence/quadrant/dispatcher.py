# src/transit/dispatcher/computation/sequence/quadrant/dispatcher.py

"""
Module: transit.dispatcher.computation.sequence.quadrant.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from domain import VectorNode
from operation import QuadrantProjector
from request import QuadrantSequenceRequest
from transit import SequenceDispatcher
from util import LoggingLevelRouter



class QuadrantSequenceDispatcher(SequenceDispatcher[QuadrantSequenceRequest]):
    """
    Role
        -   Performance Management

    Responsibilities:
        1.  Distribute requests among workers then send the result to the correct client

    Attributes:
        worker: QuadrantProjector
    Provides:
        -   def  execute(self, request: QuadrantSequenceRequest) -> ComputationResult

    Super Class:
        SequenceDispatcher
    """
    
    def __init__(self, worker: Optional[QuadrantProjector] | None = None):
        """
        Args:
            worker: Optional[QuadrantProjector]
        """
        super().__init__(worker=worker or QuadrantProjector())
        
    @property
    def worker(self) -> QuadrantProjector:
        return cast(QuadrantProjector, super().worker)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, request: QuadrantSequenceRequest) -> ComputationResult:
        """
        Send QuadrantSequenceComputationRequest to a worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  If the computation result is empy send a ComputationResult.empty otherwise, send
                the success result.
        Args:
            request: QuadrantSequenceComputationRequest
        Result:
            ComputationResult[List[QuadrantSequence]]
        Raises:
            QuadrantSequenceDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request to a worker. ---#
        result = self.worker.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                QuadrantSequenceDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=QuadrantSequenceDispatcherException.MSG,
                    err_code=QuadrantSequenceDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        value = cast(VectorNode, result.payload)
        return ComputationResult.success(value)
