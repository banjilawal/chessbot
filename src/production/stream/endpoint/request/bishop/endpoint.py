# src/production/stream/endpoint/request/bishop/endpoint.py

"""
Module: production.stream.endpoint.request.bishop.endpoint
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Tuple

from artifcat import ComputationResult
from production import SequenceRequestTupler
from request import (
    BishopTopologyRequest,
    DiagonalSequenceRequest, NortheastSequenceRequest,
    NorthwestSequenceRequest,
)
from space import NortheastDiagonal, NorthwestDiagonal
from util import IdFactory, LoggingLevelRouter


class BishopSequenceRequestTupler(
    SequenceRequestTupler[
        BishopTopologyRequest
    ]
):
    

    @LoggingLevelRouter.monitor
    def execute(self, request: BishopTopologyRequest) -> ComputationResult:
        # --- Extract the originating vector. ---#
        origin = request.origin
        
        # --- Create the spaces. ---#
        northeast_space = NortheastDiagonal(origin)
        northwest_space = NorthwestDiagonal(origin)
        
        # --- Build the requests. ---#
        northeast_sequence_request = NortheastSequenceRequest(
            space=northeast_space,
            id=IdFactory.next_id(class_name="Request")
        )
        northwest_sequence_request = NorthwestSequenceRequest(
            space=northwest_space,
            id=IdFactory.next_id(class_name="Request")
        )
        
        requests: Tuple[DiagonalSequenceRequest,] = tuple(
            [
                northeast_sequence_request,
                northwest_sequence_request,
            ]
        )
        return ComputationResult.success(requests)