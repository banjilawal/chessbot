# src/operation/computation/topology/offset/pawn/developed/worker.py

"""
Module: operation.computation.topology.offset.pawn.developed.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from domain import Offset
from operation import PawnTopology
from request import (
    DevelopedTopologyPermissionRequest, DevelopedTopologyRequest, BatchOffsetRequest,
)

from transit import DevelopedTopologyPermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class DevelopedPawnTopology(
    PawnTopology[DevelopedTopologyRequest]
):
    """
     Role:
         -  Topology

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Developed from a set of SequenceRequests
            built for each Diagonal.

     Attributes:
        offset_schema: Offset.DEVELOPED
        permitter: DevelopedTopologyPermissionDispatcher
        
     Provides:

     Super Class:
        PawnTopology
     """
    
    def __init__(
            self,
            offset_schema: Optional[Offset]| None = None,
            permitter: Optional[DevelopedTopologyPermissionDispatcher] | None = None,
    ):
        """
        Args:
            offset_schema: Optional[Offset]
            permitter: Optional[DevelopedTopologyPermissionDispatcher]
        """
        super().__init__(
            offset_schema=offset_schema or Offset.DEVELOPED_PAWN,
            permitter=permitter or DevelopedTopologyPermissionDispatcher(),
        )
    
    @property
    def permitter(self) -> DevelopedTopologyPermissionDispatcher:
        return cast(DevelopedTopologyPermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: DevelopedTopologyRequest) -> ComputationResult:
        """
        Get the next Vector using addition.

        Args:
            request: DevelopedTopologyRequest
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
             DevelopedTopologyException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- GET_WORK_AUTHORIZATION ---#
        decision = self.permitter.execute(
            candidate=DevelopedTopologyPermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case where the request is not authorized.
        if decision.request_is_denied:
            return ComputationResult.failure(
                DevelopedTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelopedTopologyException.MSG,
                    err_code=DevelopedTopologyException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        transaction_request = decision.transaction_request
        
        # Handle the case where the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=DevelopedTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelopedTopologyException.MSG,
                    err_code=DevelopedTopologyException.ERR_CODE,
                    ex=DevelopedTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=DevelopedTopologyRequestNullException.MSG,
                        err_code=DevelopedTopologyRequestNullException.ERR_CODE,
                    )
                )
            )
        # --- EXTRACT_THE_TRANSACTION_PARTICIPANTS ---#
        origin = transaction_request.origin
        basis = self.offset_schema.basis
        
        # --- PERFORM_TRANSACTION_AND_STATE_MANAGEMENT_WORK ---#
        offset = self.offsetter.execute(
            BatchOffsetRequest(
                origin=origin,
                basis=basis,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case where the offset request is not granted
        if offset.is_failure:
            # Send an exception chain in the result.
            return ComputationResult.failure(
                DevelopedTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DevelopedTopologyException.MSG,
                    err_code=DevelopedTopologyException.ERR_CODE,
                    ex=offset.exception
                ),
            )
        tree = cast(VectorNodeTree, offset.payload)
        # --- SEND_THE_WORK_PRODUCT ---#
        return ComputationResult.success(tree)