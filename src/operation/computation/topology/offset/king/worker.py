# src/operation/computation/topology/offset/king/worker.py

"""
Module: operation.computation.topology.offset.king.worker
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
    KingTopologyPermissionRequest,
    KingTopologyRequest,
    BatchOffsetRequest,
)
from transit import KingTopologyPermissionDispatcher

from util import IdFactory, LoggingLevelRouter


class KingTopology(
    OffsetTopology[
        KingTopologyRequest
    ]
):
    """
     Role:
         -  Topology

     Responsibilities:
        1.  Creates a VectorNodeTreeRequest for a King from a set of SequenceRequests
            built for each Diagonal.

     Attributes:
        offset_schema: Offset.KING
        permitter: KingTopologyPermissionDispatcher
        
     Provides:

     Super Class:
        OffsetTopology
     """
    
    def __init__(
            self,
            offset_schema: Optional[Offset]| None = None,
            permitter: Optional[KingTopologyPermissionDispatcher] | None = None,
    ):
        """
        Args:
            offset_schema: Optional[Offset]
            permitter: Optional[KingTopologyPermissionDispatcher]
        """
        super().__init__(
            offset_schema=offset_schema or Offset.KING,
            permitter=permitter or KingTopologyPermissionDispatcher(),
        )
    
    @property
    def permitter(self) -> KingTopologyPermissionDispatcher:
        return cast(KingTopologyPermissionDispatcher, super().permitter)
    
    @LoggingLevelRouter.monitor
    def execute(self, request: KingTopologyRequest) -> ComputationResult:
        """
        Get the next Vector using addition.

        Args:
            request: KingTopologyRequest
        Returns:
            ComputationResult[VectorNodeTree]
        Raises:
             KingTopologyException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- GET_WORK_AUTHORIZATION ---#
        decision = self.permitter.execute(
            candidate=KingTopologyPermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case where the request is not authorized.
        if decision.request_is_denied:
            return ComputationResult.failure(
                KingTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTopologyException.MSG,
                    err_code=KingTopologyException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        transaction_request = decision.transaction_request
        
        # Handle the case where the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=KingTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTopologyException.MSG,
                    err_code=KingTopologyException.ERR_CODE,
                    ex=KingTopologyRequestNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=KingTopologyRequestNullException.MSG,
                        err_code=KingTopologyRequestNullException.ERR_CODE,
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
                KingTopologyException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=KingTopologyException.MSG,
                    err_code=KingTopologyException.ERR_CODE,
                    ex=offset.exception
                ),
            )
        tree = cast(VectorNodeTree, offset.payload)
        # --- SEND_THE_WORK_PRODUCT ---#
        return ComputationResult.success(tree)