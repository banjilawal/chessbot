# src/microservice/computation/sequence/microservice.py

"""
Module: microservice.computation.sequence.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from typing import Optional, cast

from artifcat import ComputationResult
from collection import SequenceNodeChain
from microservice import ComputationMicroservice
from request import SequenceRequest
from transit import SequenceDispatcher
from util import LoggingLevelRouter


class SequenceMicroservice(
    ComputationMicroservice[
        SequenceRequest
    ]
):
    """
    Role:
        -   API
        -   Stateless Microservice

    Responsibilities:
        1.  Baremetal service request API.
        2.  Maintain the computation-validation security lifecycle.

    Attributes:
        dispatcher: SequenceDispatcher

    Provides:
        -   def execute(request: SequenceRequest) -> ComputationResult

    Super Class:
        ComputationMicroservice
    """
    
    def __init__(
        self,
        dispatcher: Optional[SequenceDispatcher] | None = None,
    ):
        """
        Args:
            dispatcher: Optional[SequenceDispatcher]
        """
        super().__init__(dispatcher=dispatcher or SequenceDispatcher())
    
    @property
    def dispatcher(self) -> SequenceDispatcher:
        return cast(SequenceDispatcher, super().dispatcher)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: SequenceRequest) -> ComputationResult:
        """
        Handles SequenceRequests.

        Action:
            1.  Send an exception chain in the ComputationResult if the request is
                not fulfilled.
            2.  Otherwise, send the Computation success result.
        Args:
            request: SequenceRequest
        Result:
            ComputationResult[Chain]
        Raises:
            SequenceMicroserviceException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Dispatch the request to a worker. ---#
        result = self.dispatcher.execute(request)
        
        # Handle the case where the worker does not fulfil the request.
        if result.is_failure:
            # Send an exception chain in the result.
            ComputationResult.failure(
                SequenceMicroserviceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SequenceMicroserviceException.MSG,
                    err_code=SequenceMicroserviceException.ERR_CODE,
                    ex=result.exception,
                )
            )
        # --- Forward the work product to the client. ---#
        solution = cast(SequenceNodeChain, result.payload)
        return ComputationResult.success(solution)