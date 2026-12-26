# src/operation/computation/offset/worker.py

"""
Module: operation.computation.offset.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeChain, VectorNodeTree
from controller import VectorController
from domain import Vector, VectorNode
from microservice import VectorNodeInsertionMicroservice
from operation import Computer
from request import (
    AppendVectorNodeRequest, BatchOffsetPermissionRequest, BatchOffsetRequest,
    VectorAdditionRequest
)
from transit import OffsetTreePermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class BatchOffsetter(Computer[BatchOffsetRequest]):
    """
    Role:
        -   Transaction Worker

    Responsibilities:
        1.  Build a VectorNodeTree whose branches are one-node-long.

    Attributes:
        compute: VectorController
        inserter: VectorNodeInsertionMicroservice
        permitter: OffsetTreePermissionDispatcher
        
    Provides:
        -   def execute(request: BatchOffsetRequest) -> ComputationResult

    Super Class:
        Computer
    """
    _compute: VectorController
    _inserter: VectorNodeInsertionMicroservice
    
    def __init__(
            self,
            compute: Optional[VectorController] | None = None,
            permitter: Optional[OffsetTreePermissionDispatcher] | None = None,
            inserter: Optional[VectorNodeInsertionMicroservice] | None = None,
    ):
        """
        Args:
            compute: Optional[VectorController]
            permitter: Optional[OffsetTreePermissionDispatcher]
            inserter: Optional[VectorNodeInsertionMicroservice]
        """
        super().__init__(permitter=permitter or OffsetTreePermissionDispatcher())
        self._compute = compute or VectorController()
        self._inserter = inserter or VectorNodeInsertionMicroservice()
    
    @property
    def compute(self) -> VectorController:
        return self._compute
    
    @property
    def inserter(self) -> VectorNodeInsertionMicroservice:
        return self._inserter
    
    @property
    def permitter(self) -> OffsetTreePermissionDispatcher:
        return cast(OffsetTreePermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: BatchOffsetRequest) -> ComputationResult:
        """
        Generate a VectorNodeTree.

        Action:
            1.  Send an exception chain in the ComputationResult if any of the
                following occur.
                -   The request is either null or not authorized.
                -   The request.basis.is_empty.
                -   A VectorAddition fails.
                -   Appending a VectorNode to chain fails.
                is not authorized.
            2.  Otherwise, send the solution in the success result.
        Args:
             request: BatchOffsetRequest
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
            BatchOffsetterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- GET_WORK_AUTHORIZATION ---#
        decision = self.permitter.execute(
            candidate=BatchOffsetPermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case where the request is not authorized.
        if decision.request_is_denied:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                BatchOffsetterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=BatchOffsetterException.MSG,
                    err_code=BatchOffsetterException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        transaction_request = decision.transaction_request
        
        # Handle the case where the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=TreeException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TreeException.MSG,
                    err_code=TreeException.ERR_CODE,
                    ex=BatchOffsetRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=BatchOffsetRequestNullException.MSG,
                        err_code=BatchOffsetRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- EXTRACT_THE_TRANSACTION_PARTICIPANTS ---#
        origin = transaction_request.origin
        basis = transaction_request.basis
        tree = VectorNodeTree(root=VectorNode(origin))

        # --- PERFORM_TRANSACTION_AND_STATE_MANAGEMENT_WORK ---#
        for delta in basis.items:
            # --- Compute the destination vector from the root. ---#
            computation = self._compute.addition.execute(
                request=VectorAdditionRequest(
                    u=origin,
                    v=delta,
                    id=IdFactory.next_id(class_name="Request")
                )
            )
            # Handle the case where the addition request is not granted.
            if computation.is_failure:
                # Send an exception chain in the result.
                return ComputationResult.failure(
                    BatchOffsetterException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=BatchOffsetterException.MSG,
                        err_code=BatchOffsetterException.ERR_CODE,
                        ex=computation.exception
                    ),
                )
            # --- Build a VectorNode from the destination vector. ---#
            content = cast(Vector, computation.payload)
            node = VectorNode(content=content)
            
            # --- Create the VectorNodeChain which will contains destination_node. ---#
            chain = VectorNodeChain()
            insertion = self.inserter.execute(
                request=AppendVectorNodeRequest(
                    item=node,
                    collection=chain,
                    id=IdFactory.next_id(class_name="Request")
                )
            )
            # Handle the case where the insertion request is not granted.
            if insertion.is_failure:
                # Send an exception chain in the result.
                return ComputationResult.failure(
                    BatchOffsetterException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=BatchOffsetterException.MSG,
                        err_code=BatchOffsetterException.ERR_CODE,
                        ex=insertion.exception
                    ),
                )
            # --- Add the chain to any exiting branches. ---#
            tree.branches.append(chain)
            
        # --- SEND_THE_WORK_PRODUCT ---#
        return ComputationResult.success(tree)