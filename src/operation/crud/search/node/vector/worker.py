# src/operation/crud/search/node/vector/worker.py

"""
Module: operation.crud.search.node.vector.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import List, Optional, cast

from artifcat import SearchResult
from collection import VectorNodeChain
from domain import Vector, VectorNode
from err import VectorSearcherException, SearchRouteCoverageException
from operation import ModelSearcher
from transit import VectorNodeSearchPermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class VectorNodeSearcher(NodeSearcher[VectorNodeSearchRequest]):
    """
    Role:
        -   Transaction Worker

    Responsibilities:
        1.  Executes an VectorNodeSearchRequest

    Attributes:
        permitter: VectorNodeSearchPermissionDispatcher

    Provides:
        -   def execute(request: VectorNodeSearchRequest) -> SearchResult[List[Vector]]

    Super Class:
        ModelSearcher
    """
    
    def __init__(
            self,
            permitter: Optional[VectorNodeSearchPermissionDispatcher] | None = None,
    ):
        """
        Args:
            permitter: Optional[VectorNodeSearchPermissionDispatcher]
        """
        super().__init__(permitter=permitter or VectorNodeSearchPermissionDispatcher())
    
    @property
    def permitter(self) -> VectorNodeSearchPermissionDispatcher:
        return cast(VectorNodeSearchPermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: VectorNodeSearchRequest) -> SearchResult[List[VectorNode]]:
        """
        Search an VectorNodeChain for context matches.
        
        Action:
            1.  Send an exception chain in the SearchResult if any of the following
                occur.
                    -   The request is denied.
                    -   An approved request lacks either the VectorNodeSearchRequest or
                        its PermissionRequest.
            2.  If the search result is empy send a SearchResult.empty otherwise, send
                the success result.
        Args:
            request: VectorNodeSearchRequest
        Result:
            SearchResult[List[Vector]]
        Raises:
            VectorSearcherException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where the request is denied.
        decision = self.permitter.execute(
            candidate=VectorNodeSearchPermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="VectorNodeSearchPermissionRequest")
            )
        )
        if decision.request_is_denied:
            # Send an exception chain in the result.
            return SearchResult.failure(
                VectorSearcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorSearcherException.MSG,
                    err_code=VectorSearcherException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        transaction_request = cast(
            VectorNodeSearchRequest,
            decision.transaction_request
        )
        # --- EXTRACT_THE_TRANSACTION_PARTICIPANTS ---#
        context = transaction_request.context
        collection = transaction_request.collection
        
        # Ge the context attributes for routing.

        x = context.x
        y = context.y
        vector = context.vector
        offset = context.offset
        # Initialize the result.
        result = SearchResult.failure(
            SearchRouteCoverageException(
                cls_mthd=method,
                cls_name=self.__class__.__name__,
            )
        )
        # --- PERFORM_TRANSACTION_AND_STATE_MANAGEMENT_WORK ---#

        # Entry point into finding by x.
        if x is not None:
            result = self._find_by_x(x=x, collection=collection)
        # Entry point into finding by y.
        if x is not None:
            result = self._find_by_y(y=y, collection=collection)
        # Entry point int finding by offset.
        if offset is not None:
            result = self._find_by_offset(offset=offset, collection=collection)
        # Entry point int finding by offset.
        if vector is not None:
            result = self._find_by_vector(vector=vector, collection=collection)
        # Handle the case where attribute is not covered.
        if result.is_failure:
            return SearchResult.failure(
                VectorSearcherException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorSearcherException.MSG,
                    err_code=VectorSearcherException.ERR_CODE,
                    ex=result.exception,
                )
            )
        # --- PERFORM_TRANSACTION_AND_STATE_MANAGEMENT_WORK ---#
        
        # Handle the case where no matches were found.
        if result.is_empty:
            return SearchResult.empty()
        # Otherwise send the
        matches =  cast(List[Vector], result.payload)
        return SearchResult.success(matches)
        
    def _find_by_y(
            self,
            y: int,
            collection: VectorNodeChain,
    ) -> SearchResult:
        """y_context handler"""
        matches: List[VectorNode] = []
        cursor = collection.iterator
        while cursor.has_next:
            node = cast(Vector, cursor)
            vector = node.content
            if vector is not None and vector.y == y:
                matches.append(node)
        if len(matches) == 0:
            return SearchResult.empty()
        return SearchResult.succes(matches)
    
    def _find_by_x(
            self,
            x: int,
            collection: VectorNodeChain,
    ) -> SearchResult:
        """x_context handler"""
        matches: List[VectorNode] = []
        cursor = collection.iterator
        while cursor.has_next:
            node = cast(Vector, cursor)
            vector = node.content
            if vector is not None and vector.x == x:
                matches.append(node)
        if len(matches) == 0:
            return SearchResult.empty()
        return SearchResult.succes(matches)
    
    def _find_by_vector(
            self,
            vector: Vector,
            collection: VectorNodeChain,
    ) -> SearchResult:
        """vector_context handler"""
        matches: List[VectorNode] = []
        cursor = collection.iterator
        while cursor.has_next:
            node = cast(Vector, cursor)
            content = node.content
            if content is not None and content == vector:
                matches.append(node)
        if len(matches) == 0:
            return SearchResult.empty()
        return SearchResult.succes(matches)
    
    def _find_by_offset(
            self,
            offset: int,
            collection: VectorNodeChain,
    ) -> SearchResult:
        """offset_context handler"""
        counter = 0
        matches: List[VectorNode] = []
        cursor = collection.iterator
        while cursor.has_next or counter < offset:
            counter = counter + 1
            cursor = cursor.next
        if cursor is None or cursor.is_empty:
            return SearchResult.empty()
        macthes.append(cursor)
        return SearchResult.succes(matches)


        