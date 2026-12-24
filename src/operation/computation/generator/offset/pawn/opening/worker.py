# src/operation/computation/generator/offset/pawn/opening/worker.py

"""
Module: operation.computation.generator.offset.pawn.opening.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeChain, VectorNodeTree
from domain import Offset, Vector, VectorNode
from operation import OffsetTopology
from request import (
    AppendVectorNodeRequest, OpeningTopologyPermissionRequest,
    OpeningTopologyRequest, VectorAdditionRequest,
)
from transit import OpeningTopologyPermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class OpeningTopology(
    OffsetTopology[OpeningTopologyRequest]
):
    """
     Role:
         -  Generator

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Opening from a set of SequenceRequests
            built for each Diagonal.

     Attributes:
        offset_schema: Offset.OPENING
        permitter: OpeningTopologyPermissionDispatcher
        
     Provides:

     Super Class:
        OffsetTopology
     """
    
    def __init__(
            self,
            offset_schema: Optional[Offset]| None = None,
            permitter: Optional[OpeningTopologyPermissionDispatcher] | None = None,
    ):
        """
        Args:
            offset_schema: Optional[Offset]
            permitter: Optional[OpeningTopologyPermissionDispatcher]
        """
        super().__init__(
            offset_schema=offset_schema or Offset.OPENING,
            permitter=permitter or OpeningTopologyPermissionDispatcher(),
        )
    
    @property
    def permitter(self) -> OpeningTopologyPermissionDispatcher:
        return cast(OpeningTopologyPermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: OpeningTopologyRequest) -> ComputationResult:
        """
        Get the next Vector using addition.

        Args:
            request: OpeningTopologyRequest
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
             OpeningTopologyException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get work authorization. ---#
        decision = self.permitter.execute(
            candidate=OpeningTopologyPermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the request is not authorized.
        if decision.request_is_denied:
            return ComputationResult.failure(
                OpeningTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OpeningTopologyException.MSG,
                    err_code=OpeningTopologyException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the requests for additional processing. ---#
        transaction_request = decision.transaction_request
        
        # Handle the case that the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=OpeningTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OpeningTopologyException.MSG,
                    err_code=OpeningTopologyException.ERR_CODE,
                    ex=OpeningTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=OpeningTopologyRequestNullException.MSG,
                        err_code=OpeningTopologyRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- Extract the transaction participants. ---#
        origin = transaction_request.origin
        basis = self.offset.pawn_schema.basis
 
        # --- Perform transaction and state management work. ---#
        tree = VectorNodeTree(root=VectorNode(origin))
        
        for delta in basis.items:
            # --- Compute the destination vector from the root. ---#
            computation = self.compute.addition.execute(
                request=VectorAdditionRequest(
                    u=origin,
                    v=delta,
                    id=IdFactory.next_id(class_name="Request")
                )
            )
            # Handle the case that the addition request is not granted.
            if computation.is_failure:
                # Send an exception chain in the result.
                return ComputationResult.failure(
                    OpeningTopologyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=OpeningTopologyException.MSG,
                        err_code=OpeningTopologyException.ERR_CODE,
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
                    OpeningTopologyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=OpeningTopologyException.MSG,
                        err_code=OpeningTopologyException.ERR_CODE,
                        ex=insertion.exception
                    ),
                )
            # --- Add the chain to any exiting branches. ---#
            tree.branches.append(chain)
        
        # --- Send the work product. ---#
        return ComputationResult.success(tree)