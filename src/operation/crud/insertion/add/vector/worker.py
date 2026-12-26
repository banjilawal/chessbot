# src/operation/crud/insertion/add/vector/worker.py

"""
Module: operation.crud.insertion.add.vector.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

import curses
from typing import Optional, cast

from artifcat import InsertionResult
from operation import NodeAdder
from request import AppendVectorNodePermissionRequest, AppendVectorNodeRequest
from transit import AddVectorNodePermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class VectorNodeAdder(NodeAdder[AppendVectorNodeRequest]):
    """
    Role:
        -   Transaction Worker

    Responsibilities:
        1.  Executes an AddVectorNodeRequest

    Attributes:
        permitter: AddVectorNodePermissionDispatcher

    Provides:
        -   def execute(request: AddVectorNodeRequest) -> InsertionResult

    Super Class:
        NodeAdder
    """
    
    def __init__(
            self,
            permitter: Optional[AddVectorNodePermissionDispatcher] | None = None,
    ):
        """
        Args:
            permitter: Optional[AddVectorNodePermissionDispatcher]
        """
        super().__init__(permitter=permitter or AddVectorNodePermissionDispatcher())
    
    @property
    def permitter(self) -> AddVectorNodePermissionDispatcher:
        return cast(AddVectorNodePermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: AppendVectorNodeRequest) -> InsertionResult:
        """
        Add a new, unique vector to the collection.
        
        Action:
            1.  Send an exception in the InsertionResult if any of the following occur.
                    -   The request is denied.
                    -   An approval lacks either the AddVectorNodeRequest or its
                        PermissionRequest.
            2.  Otherwise, append to the collection before sending the success.
        Args:
            request: AddVectorNodeRequest
        Result:
            InsertionResult
        Raises:
            VectorNodeAdderException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where the permission_permitter sends a denial.
        decision = self.permitter.execute(
            candidate=AppendVectorNodePermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="AppendVectorNodePermissionRequest"),
            )
        )
        if decision.request_is_denied:
            # Send a failure in the Result
            return InsertionResult.failure(
                VectorNodeAdderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeAdderException.MSG,
                    err_code=VectorNodeAdderException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        transaction_request = cast(AppendVectorNodeRequest, decision.transaction_request)
        
        # --- EXTRACT_THE_TRANSACTION_PARTICIPANTS ---#
        node = transaction_request.item
        offset = transaction_request.offset
        collection = transaction_request.collection
        
        # --- PERFORM_TRANSACTION_AND_STATE_MANAGEMENT_WORK ---#
        counter = 0
        size = collectzion.size
        cursor = collection.iterator
        while counter < offset and cursor.has_next:
            cursor = cursor.next
            counter = counter + 1
        node.previous = cursor
        node.next = cursor.next
        cursor.next = node
        collection.size = size + 1
        
        # --- Forward the work product to the client. ---#
        return InsertionResult.success()