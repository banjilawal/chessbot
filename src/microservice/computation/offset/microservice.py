# src/microservice/computation/offset/microservice.py

"""
Module: microservice.computation.offset.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from microservice import ComputationMicroservice
from request import BatchOffsetRequest
from util import LoggingLevelRouter


class BatchOffsetMicroservice(
    ComputationMicroservice[
        BatchOffsetRequest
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
        dispatcher: BatchOffsetDispatcher

    Provides:
        -   def execute(request: BatchOffsetRequest) -> ComputationResult

    Super Class:
        ComputationMicroservice
    """
    
    def __init__(
        self,
        dispatcher: Optional[BatchOffsetDispatcher] | None = None,
    ):
        """
        Args:
            dispatcher: Optional[BatchOffsetDispatcher]
        """
        super().__init__(dispatcher=dispatcher or BatchOffsetDispatcher())
    
    @property
    def dispatcher(self) -> BatchOffsetDispatcher:
        return cast(BatchOffsetDispatcher, super().dispatcher)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: BatchOffsetRequest) -> ComputationResult:
        """
        Handles BatchOffsetRequests.

        Action:
            1.  Send an exception chain in the ComputationResult if the request is
                not fulfilled.
            2.  Otherwise, send the Computation success result.
        Args:
            request: BatchOffsetRequest
        Result:
            ComputationResult[Chain]
        Raises:
            BatchOffsetMicroserviceException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Dispatch the request to a worker. ---#
        result = self.dispatcher.execute(request)
        
        # Handle the case where the worker does not fulfil the request.
        if result.is_failure:
            # Send an exception chain in the result.
            ComputationResult.failure(
                BatchOffsetMicroserviceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BatchOffsetMicroserviceException.MSG,
                    err_code=BatchOffsetMicroserviceException.ERR_CODE,
                    ex=result.exception,
                )
            )
        # --- Forward the work product to the client. ---#
        solution = cast(VectorNodeTree, result.payload)
        return ComputationResult.success(solution)