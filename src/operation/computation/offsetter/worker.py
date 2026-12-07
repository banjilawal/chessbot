# src/operation/computation/topology/offset/worker.py

"""
Module: operation.computation.topology.offset.worker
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
from fabrication import VectorBuilder
from microservice import VectorNodeInsertionMicroservice
from operation import Computer
from request import (
    AddVectorNodeRequest, AxisProjectionPermissionRequest, OffsetTopologyRequest, PermissionRequest,
    VectorAdditionRequest
)
from transit import ComputationPermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class Offsetter(Computer[OffsetTopologyRequest]):
    """
    Role:
        -   Transaction Worker

    Responsibilities:
        1.  Executes a ComputationRequest

    Attributes:
        vector_builder: VectorBuilder
        permitter: ComputationPermissionDispatcher
        
    Provides:
        -   def execute(request: T) -> ComputationResult

    Super Class:
        TopologyComputer
    """
    _vector_builder: VectorBuilder
    _compute: VectorComputationController
    _vector_node_inserter: VectorNodeInsertionMicroservice
    
    def __init__(
            self, permitter: ComputationPermissionDispatcher,
            vector_builder: Optional[VectorBuilder] | None = None,
            compute: Optional[VectorComputationController] | None = None,
            vector_node_inserter: Optional[VectorNodeInsertionMicroservice] | None = None,
    ):
        """
        Args:
            permitter: ComputationPermissionDispatcher
            vector_builder: Optional[VectorBuilder]
            compute: Optional[VectorComputationController] 
            vector_node_inserter: Optional[VectorNodeInsertionMicroservice] 
        """
        super().__init__(permitter=permitter)
        self._vector_builder = vector_builder or VectorBuilder()
        self._compute = compute or VectorComputationController()
        self._vector_node_inserter = vector_node_inserter or VectorNodeInsertionMicroservice()
        
    @property
    def vector_builder(self) -> VectorBuilder:
        return self._vector_builder
    
    @property
    def compute(self) -> VectorComputationController:
        return self._compute
    
    @property
    def vector_node_inserter(self) -> VectorNodeInsertionMicroservice:
        return self._vector_node_inserter
    
    @property
    def permitter(self) -> ComputationPermissionDispatcher:
        return cast(ComputationPermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: OffsetTopologyRequest) -> ComputationResult:
        """
        Generate a VectorNodeTree..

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
             request: OffsetTopologyRequest
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
            OffsetterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get work authorization. ---#
        decision = self.permitter.execute(
            candidate=PermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the request is not authorized.
        if decision.request_is_denied:
            return ComputationResult.failure(
                OffsetterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetterException.MSG,
                    err_code=OffsetterException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for additional processing. ---#
        transaction_request = cast(OffsetTopologyRequest, decision.transaction_request)
        
        # --- Extract the transaction participants. ---#
        root = transaction_request.root
        offsets = transaction_request.offsets
        branches: List[VectorNodeChain] = []
        u = root.content
        
        # Handle the case that the root is empty
        if u is None:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                OffsetterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OffsetterException.MSG,
                    err_code=OffsetterException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ex=VectorNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNullException.MSG,
                        err_code=VectorNullException.ERR_CODE,
                        mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                    ),
                ),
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
                    OffsetterException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=OffsetterException.MSG,
                        err_code=OffsetterException.ERR_CODE,
                        mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                        ex=computation.exception
                    ),
                )
            # --- Build a VectorNode from the destination vector. ---#
            content = cast(Vector, computation.payload)
            node = VectorNode(content=content)
            # --- Create the VectorChain which will contains destination_node. ---#
            chain = VectorNodeChain()
            insertion = self.vector_node_inserter.execute(
                request=AddVectorNodeRequest(
                    item=node,
                    collection=chain,
                    id=IdFactory.next_id(class_name="Request")
                )
            )
            # Handle the case that the insertion request is not granted.
            if insertion.is_failure:
                # Send an exception chain in the result.
                return ComputationResult.failure(
                    OffsetterException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=OffsetterException.MSG,
                        err_code=OffsetterException.ERR_CODE,
                        mthd_rslt_type=MethodResultType.COMPUTATION_RESULT,
                        ex=insertion.exception
                    ),
                )
            # --- Add the chain to any exiting branches. ---#
            branches.append(chain)
        # --- Send the work product. ---#
        tree = VectorNodeTree(root=root, branches=branches)
        return ComputationResult.success(tree)