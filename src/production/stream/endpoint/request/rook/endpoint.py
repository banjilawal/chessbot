# src/production/stream/endpoint/request/rook/endpoint.py

"""
Module: production.stream.endpoint.request.rook.endpoint
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Tuple

from artifcat import ComputationResult
from collection import AxialSequenceRequestBasis
from production import SequenceRequestTupler
from request import (
    RookTopologyRequest, AxialSequenceRequest,
    HorizontalSequenceRequest, VerticalSequenceRequest,
)
from space import HorizontalAxial, VerticalAxial
from util import IdFactory, LoggingLevelRouter


class RookSequenceRequestTupler(
    SequenceRequestTupler[
        RookTopologyRequest
    ]
):
    

    @LoggingLevelRouter.monitor
    def execute(self, request: RookTopologyRequest) -> ComputationResult:
        """
        Args:
            request: rookTopologyRequest
        Returns:
            ComputationResult[DiagonalSequenceRequestBasis]
        Raises:
            RookSequenceRequestTuplerException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Extract the originating vector. ---#
        origin = request.origin
        
        # --- Create the spaces. ---#
        horizontal_space = HorizontalAxial(origin)
        vertical_space = VerticalAxial(origin)
        
        # --- Build the requests. ---#
        horizontal_sequence_request = HorizontalSequenceRequest(
            space=horizontal_space,
            id=IdFactory.next_id(class_name="Request")
        )
        vertical_sequence_request = VerticalSequenceRequest(
            space=vertical_space,
            id=IdFactory.next_id(class_name="Request")
        )
        
        items: Tuple[AxialSequenceRequest,] = tuple(
            [
                horizontal_sequence_request,
                vertical_sequence_request,
            ]
        )
        basis = AxialSequenceRequestBasis(items)
        return ComputationResult.success(basis)