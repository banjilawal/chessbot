# src/transit/dispatcher/crud/deletion/remove/vector/dispatcher.py

"""
Module: transit.dispatcher.crud.deletion.remove.vector.dispatcher
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import DeletionResult
from domain import VectorNode
from err import VectorNodeRemoverDispatcherException
from operation import VectorNodeRemover
from request import VectorNodeRemovalRequest
from transit import NodeRemovalDispatcher

from util import LoggingLevelRouter


class RemoveVectorNodeDispatcher(NodeRemovalDispatcher[VectorNodeRemovalRequest]):
    """
    Role
        -   Work Distribution

    Responsibilities:
        1.  Distribute jobs among workers.

    Attributes:
        worker: VectorNodeRemover
        
    Provides:

    Super Class:
        NodeRemovalDispatcher
    """
    
    def __init__(self, worker: Optional[VectorNodeRemover] | None = None):
        """
        Args:
            worker: Optional[VectorNodeRemover]
        """
        super().__init__(worker=worker or VectorNodeRemover())
        
    @property
    def worker(self) -> VectorNodeRemover:
        return cast(VectorNodeRemover, super().worker)
        

    @LoggingLevelRouter.monitor
    def execute(self, request: VectorNodeRemovalRequest) -> DeletionResult:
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
        
        # --- HANDOFF_THE_REQUEST_TO_A_WORKER ---#
        result = self.worker.execute(request)
        
        # Handle the case where the request is not fulfilled.
        if result.is_failure:
            # Send the exception chain in the result.
            return DeletionResult.failure(
                VectorNodeRemoverDispatcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeRemoverDispatcherException.MSG,
                    err_code=VectorNodeRemoverDispatcherException.ERR_CODE,
                    ex=result.exception
                )
            )
        # Handle the case where deletion target does not exist.
        if result.is_nothing_to_delete:
            return DeletionResult.nothing_to_delete()
        # --- FORWARD_THE_WORK_PRODUCT_TO_THE_CALLER ---#
        node = cast(VectorNode, result.payload)
        return DeletionResult.success(node)
