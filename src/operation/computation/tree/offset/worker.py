# src/operation/computation/tree/offset/worker.py

"""
Module: operation.computation.tree.offset.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import List, Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeChain, VectorNodeTree
from controller import VectorComputationController
from domain import Vector, VectorNode
from err import VectorNullException
from microservice import VectorNodeInsertionMicroservice
from operation import Computer
from request import (
    AppendVectorNodeRequest, OffsetTreePermissionRequest, OffsetTreeRequest,
    VectorAdditionRequest
)
from util import IdFactory, LoggingLevelRouter


class OffsetTree(Computer[OffsetTreeRequest]):
    """
    Role:
        -   Transaction Worker

    Responsibilities:
        1.  Executes a ComputationRequest

    Attributes:
        compute: VectorComputationController
        inserter: VectorNodeInsertionMicroservice
        permitter: OffsetTreePermissionDispatcher
        
    Provides:
        -   def execute(request: OffsetTreeRequest) -> ComputationResult

    Super Class:
        Computer
    """
    _compute: VectorComputationController
    _inserter: VectorNodeInsertionMicroservice
    
    def __init__(
            self,
            compute: Optional[VectorComputationController] | None = None,
            permitter: Optional[OffsetTreePermissionDispatcher] | None = None,
            inserter: Optional[VectorNodeInsertionMicroservice] | None = None,
    ):
        """
        Args:
            compute: Optional[VectorComputationController]
            permitter: Optional[OffsetTreePermissionDispatcher]
            inserter: Optional[VectorNodeInsertionMicroservice]
        """
        super().__init__(permitter=permitter or OffsetTreePermissionDispatcher())
        self._compute = compute or VectorComputationController()
        self._inserter = inserter or VectorNodeInsertionMicroservice()
    
    @property
    def compute(self) -> VectorComputationController:
        return self._compute
    
    @property
    def inserter(self) -> VectorNodeInsertionMicroservice:
        return self._inserter
    
    @property
    def permitter(self) -> OffsetTreePermissionDispatcher:
        return cast(OffsetTreePermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: OffsetTreeRequest) -> ComputationResult:
        """
        Generate a VectorNodeTree.

        Action:
            1.  Send an exception chain in the ComputationResult if either the request
                is not authorized.
            2.  If any of the following occur while the iterating through the request.offsets,
                send an exception chain in the ComputationResult.
                    -   Adding the offset_vector to the root_node.vector fails.
                    -   The node created from terminal_vector cannot be inserted into the current
                        VectorNodeChain.
            3.  Otherwise, append the current vector_node_chain into the branches.
            4.  After the iteration, send the solution in the success result.
        Args:
             request: OffsetTreeRequest
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
            OffsetTreeException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get work authorization. ---#
        decision = self.permitter.execute(
            candidate=OffsetTreePermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the request is not authorized.
        if decision.request_is_denied:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                OffsetTreeException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetTreeException.MSG,
                    err_code=OffsetTreeException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for additional processing. ---#
        transaction_request = decision.transaction_request
        
        # Handle the case that the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=TreeException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TreeException.MSG,
                    err_code=TreeException.ERR_CODE,
                    ex=OffsetTreeRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=OffsetTreeRequestNullException.MSG,
                        err_code=OffsetTreeRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- Extract the transaction participants. ---#
        root = transaction_request.root
        offsets = transaction_request.offsets
        branches: List[VectorNodeChain] = []
        u = root.content
        
        # Handle the case that the root_node does not contain a Vector.
        if u is None:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                OffsetTreeException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetTreeException.MSG,
                    err_code=OffsetTreeException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ex=VectorNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNullException.MSG,
                        err_code=VectorNullException.ERR_CODE,
                    )
                )
            )
        # --- Perform transaction and state management work. ---#
        for offset in offsets.to_list:
            # --- Compute the destination vector from the root. ---#
            computation = self._compute.addition.execute(
                request=VectorAdditionRequest(
                    u=u,
                    v=offset,
                    id=IdFactory.next_id(class_name="Request")
                )
            )
            # Handle the case that the addition request is not granted.
            if computation.is_failure:
                # Send an exception chain in the result.
                return ComputationResult.failure(
                    OffsetTreeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=OffsetTreeException.MSG,
                        err_code=OffsetTreeException.ERR_CODE,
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
            # Handle the case that the insertion request is not granted.
            if insertion.is_failure:
                # Send an exception chain in the result.
                return ComputationResult.failure(
                    OffsetTreeException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=OffsetTreeException.MSG,
                        err_code=OffsetTreeException.ERR_CODE,
                        ex=insertion.exception
                    ),
                )
            # --- Add the chain to any exiting branches. ---#
            branches.append(chain)
            
        # --- Send the work product. ---#
        tree = VectorNodeTree(root=root, branches=branches)
        return ComputationResult.success(tree)