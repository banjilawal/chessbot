# src/operation/computation/topology/offset/knight/worker.py

"""
Module: operation.computation.topology.offset.knight.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ComputationResult
from collection import VectorNodeTree
from domain import Offset
from operation import OffsetTopology
from request import (
    KnightTopologyPermissionRequest,
    KnightTopologyRequest,
    BatchOffsetRequest,
)
from transit import KnightTopologyPermissionDispatcher

from util import IdFactory, LoggingLevelRouter


class KnightTopology(
    OffsetTopology[
        KnightTopologyRequest
    ]
):
    """
     Role:
         -  Topology

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a Knight from a set of SequenceRequests
            built for each Diagonal.

     Attributes:
        offset_schema: Offset.KNIGHT
        permitter: KnightTopologyPermissionDispatcher
        
     Provides:

     Super Class:
        OffsetTopology
     """
    
    def __init__(
            self,
            offset_schema: Optional[Offset]| None = None,
            permitter: Optional[KnightTopologyPermissionDispatcher] | None = None,
    ):
        """
        Args:
            offset_schema: Optional[Offset]
            permitter: Optional[KnightTopologyPermissionDispatcher]
        """
        super().__init__(
            offset_schema=offset_schema or Offset.KNIGHT,
            permitter=permitter or KnightTopologyPermissionDispatcher(),
        )
    
    @property
    def permitter(self) -> KnightTopologyPermissionDispatcher:
        return cast(KnightTopologyPermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: KnightTopologyRequest) -> ComputationResult:
        """
        Get the next Vector using addition.

        Args:
            request: KnightTopologyRequest
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
             KnightTopologyException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- GET_WORK_AUTHORIZATION ---#
        decision = self.permitter.execute(
            candidate=KnightTopologyPermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case where the request is not authorized.
        if decision.request_is_denied:
            return ComputationResult.failure(
                KnightTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KnightTopologyException.MSG,
                    err_code=KnightTopologyException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        transaction_request = decision.transaction_request
        
        # Handle the case where the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=KnightTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KnightTopologyException.MSG,
                    err_code=KnightTopologyException.ERR_CODE,
                    ex=KnightTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=KnightTopologyRequestNullException.MSG,
                        err_code=KnightTopologyRequestNullException.ERR_CODE,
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
                KnightTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KnightTopologyException.MSG,
                    err_code=KnightTopologyException.ERR_CODE,
                    ex=offset.exception
                ),
            )
        tree = cast(VectorNodeTree, offset.payload)
        # --- SEND_THE_WORK_PRODUCT ---#
        return ComputationResult.success(tree)