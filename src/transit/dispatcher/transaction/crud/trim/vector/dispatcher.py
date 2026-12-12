# src/transit/dispatcher/crud/trim/vector/dispatcher.py

"""
Module: transit.dispatcher.crud.trim.vector.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import TrimResult
from collection import VectorNodeChain
from err import VectorNodeChainTrimDispatcherException
from operation import VectorNodeChainTrimmer
from request import VectorNodeChainTrimRequest
from transit import ChainTrimDispatcher

from util import LoggingLevelRouter


class VectorNodeChainTrimDispatcher(ChainTrimDispatcher[VectorNodeChainTrimRequest]):
    """
    Role
        -   Process Flow

    Responsibilities:
        1.  Distribute jobs between worker then forward the results to clients.

    Attributes:
        worker: VectorNodeChainTrimmer
        
    Provides:

    Super Class:
        ChainTrimDispatcher
    """
    
    def __init__(self, worker: Optional[VectorNodeChainTrimmer] | None = None):
        """
        Args:
            worker: Optional[VectorNodeChainTrimmer]
        """
        super().__init__(worker=worker or VectorNodeChainTrimmer())
        
    @property
    def worker(self) -> VectorNodeChainTrimmer:
        return cast(VectorNodeChainTrimmer, super().worker)
        

    @LoggingLevelRouter.monitor
    def execute(self, request: VectorNodeChainTrimRequest) -> TrimResult:
        """
        Search an VectorStack for context matches.

        Action:
            1.  Send an exception chain in the SearchResult if any of the following
                occur.
                    -   The request is denied.
                    -   An approved request lacks either the VectorSearchRequest or
                        its PermissionRequest.
            2.  If the search result is empy send a SearchResult.empty otherwise, send
                the success result.
        Args:
            request: VectorSearchRequest
        Result:
            SearchResult[List[Vector]]
        Raises:
            VectorSearcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request to a worker. ---#
        result = self.worker.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if result.is_failure:
            # Send the exception chain in the result.
            return TrimResult.failure(
                VectorNodeChainTrimDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeChainTrimDispatcherException.MSG,
                    err_code=VectorNodeChainTrimDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        chain = cast(VectorNodeChain, result.payload)
        return TrimResult.success(chain)
