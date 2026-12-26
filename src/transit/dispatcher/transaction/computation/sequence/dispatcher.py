# src/transit/dispatcher/computation/sequence/dispatcher.py

"""
Module: transit.dispatcher.computation.sequence.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeChain
from operation import Sequencer
from request import SequenceRequest
from transit import ComputationDispatcher
from util import LoggingLevelRouter


class SequenceDispatcher(
    ComputationDispatcher[
        SequenceRequest
    ]
):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute transaction jobs among workers

    Attributes:
        worker: Sequencer
    Provides:
        -   def execute(request: SequenceRequest) -> ComputationResult

    Super Class:
        ComputationDispatcher
    """
    
    def __init__(
        self,
        worker: Optional[Sequencer] | None = None,
    ):
        """
        Args:
            worker: Optional[Sequencer]
        """
        super().__init__(worker=worker or Sequencer())
        
    @property
    def worker(self) -> Sequencer:
        return cast(Sequencer, super().worker)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: SequenceRequest) -> ComputationResult:
        """
        Send SequenceRequest to a worker.

        Action:
            1.  Send an exception chain in the ComputationResult if the worker fails.
            2.  If the Computation result is empy send a ComputationResult.empty otherwise, send
                the success result.
        Args:
            request: SequenceRequest
        Result:
            ComputationResult[List[Sequence]]
        Raises:
            SequenceDispatcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- HANDOFF_THE_REQUEST_TO_A_WORKER ---#
        result = self.worker.execute(request)
        
        # Handle the case where the request is not fulfilled.
        if result.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                SequenceDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequenceDispatcherException.MSG,
                    err_code=SequenceDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- FORWARD_THE_WORK_PRODUCT_TO_THE_CALLER ---#
        solution = cast(VectorNodeChain, result.payload)
        return ComputationResult.success(solution)
