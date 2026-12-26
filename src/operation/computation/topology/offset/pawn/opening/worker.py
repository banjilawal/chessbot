# src/operation/computation/topology/offset/pawn/opening/worker.py

"""
Module: operation.computation.topology.offset.pawn.opening.worker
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
    OpeningTopologyPermissionRequest, OpeningTopologyRequest, BatchOffsetRequest,
)

from transit import OpeningTopologyPermissionDispatcher
from util import IdFactory, LoggingLevelRouter


class OpeningPawnTopology(
    PawnTopology[OpeningTopologyRequest]
):
    """
     Role:
         -  Topology

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Opening from a set of SequenceRequests
            built for each Diagonal.

     Attributes:
        offset_schema: Offset.OPENING
        permitter: OpeningTopologyPermissionDispatcher
        
     Provides:

     Super Class:
        PawnTopology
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
            offset_schema=offset_schema or Offset.OPENING_PAWN,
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
        
        # --- GET_WORK_AUTHORIZATION ---#
        decision = self.permitter.execute(
            candidate=OpeningTopologyPermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case where the request is not authorized.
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
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        transaction_request = decision.transaction_request
        
        # Handle the case where the transaction_request is null.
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
                OpeningTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=OpeningTopologyException.MSG,
                    err_code=OpeningTopologyException.ERR_CODE,
                    ex=offset.exception
                ),
            )
        tree = cast(VectorNodeTree, offset.payload)
        # --- SEND_THE_WORK_PRODUCT ---#
        return ComputationResult.success(tree)