# src/microservice/trim/vector/microservice.py

"""
Module: microservice.trim.vector.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import TrimResult
from collection import VectorNodeChain
from err import VectorNodeChainTrimMicroserviceException
from microservice import ChainTrimMicroservice
from request import VectorNodeChainTrimRequest
from transit import VectorNodeChainTrimDispatcher
from util import LoggingLevelRouter


class VectorNodeChainTrimMicroservice(ChainTrimMicroservice[VectorNodeChainTrimRequest]):
    """
    Role:
        -   API
        -   Stateless Microservice

    Responsibilities:
        1.  Baremetal service request API.
        2.  Maintain the trim-validation security lifecycle.

    Attributes:
        dispatcher: VectorNodeChainTrimDispatcher

    Provides:
        -   def execute(request: VectorNodeChainTrimRequest) -> TrimResult[VectorNodeChain]

    Super Class:
        ChainTrimMicroservice
    """
  
    
    def __init__(
            self,
            dispatcher: Optional[VectorNodeChainTrimDispatcher] | None = None,
    ):
        """
        Args:
            dispatcher: Optional[VectorNodeChainTrimDispatcher]
        """
        super().__init__(dispatcher=dispatcher or VectorNodeChainTrimDispatcher())
        
    @property
    def dispatcher(self) -> VectorNodeChainTrimDispatcher:
        return cast(VectorNodeChainTrimDispatcher, super().dispatcher)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: VectorNodeChainTrimRequest) -> TrimResult[VectorNodeChain]:
        """
        Handles VectorNodeChainTrimRequests.

        Action:
            1.  Send an exception chain in the TrimResult if the request is
                not fulfilled.
            2.  Otherwise, send the VectorNodeChain in the success result.
        Args:
            request: VectorSearchRequest
        Result:
            TrimResult[VectorNodeChain]
        Raises:
            VectorNodeChainTrimMicroserviceException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Dispatch the request to a worker. ---#
        result = self.dispatcher.execute(request)
        # Handle the case where the worker does not fulfil the request.
        if result.is_failure:
            # Send an exception chain in the result.
            TrimResult.failure(
                VectorNodeChainTrimMicroserviceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeChainTrimMicroserviceException.MSG,
                    err_code=VectorNodeChainTrimMicroserviceException.ERR_CODE,
                    ex=result.exception,
                )
            )
        # Handle the case where the trim_context was not found.
        if result.is_nothing_to_trim:
            return TrimResult.nothing_to_trim()
        # --- Forward the work product to the client. ---#
        chain = cast(VectorNodeChain, result.payload)
        return TrimResult.success(chain)
    
    