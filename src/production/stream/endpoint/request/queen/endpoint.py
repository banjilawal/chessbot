# src/production/stream/endpoint/request/queen/endpoint.py

"""
Module: production.stream.endpoint.request.queen.endpoint
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Tuple

from artifcat import ComputationResult
from collection import SequenceRequestBasis
from production import SequenceRequestTupler
from request import (
    HorizontalSequenceRequest, QueenTopologyRequest, NortheastSequenceRequest,
    NorthwestSequenceRequest, SequenceRequest, VerticalSequenceRequest,
)
from space import HorizontalAxial, NortheastDiagonal, NorthwestDiagonal, VerticalAxial
from util import IdFactory, LoggingLevelRouter


class QueenSequenceRequestTupler(
    SequenceRequestTupler[
        QueenTopologyRequest
    ]
):
    

    @LoggingLevelRouter.monitor
    def execute(self, request: QueenTopologyRequest) -> ComputationResult:
        """
        Args:
            request: QueenTopologyRequest
        Returns:
            ComputationResult[DiagonalSequenceRequestBasis]
        Raises:
            QueenSequenceRequestTuplerException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Extract the originating vector. ---#
        origin = request.origin
        
        # --- Create the spaces. ---#
        northeast_space = NortheastDiagonal(origin)
        northwest_space = NorthwestDiagonal(origin)
        horizontal_space = HorizontalAxial(origin)
        vertical_space = VerticalAxial(origin)
        
        # --- Build the requests. ---#
        # Northeast sequence
        northeast_sequence_request = NortheastSequenceRequest(
            space=northeast_space,
            id=IdFactory.next_id(class_name="Request")
        )
        # northwest sequence
        northwest_sequence_request = NorthwestSequenceRequest(
            space=northwest_space,
            id=IdFactory.next_id(class_name="Request")
        )
        # horizontal sequence
        horizontal_sequence_request = HorizontalSequenceRequest(
            space=horizontal_space,
            id=IdFactory.next_id(class_name="Request")
        )
        # vertical sequence
        vertical_sequence_request = VerticalSequenceRequest(
            space=vertical_space,
            id=IdFactory.next_id(class_name="Request")
        )
        
        items: Tuple[SequenceRequest,] = tuple(
            [
                northeast_sequence_request,
                northwest_sequence_request,
                horizontal_sequence_request,
                vertical_sequence_request,
            ]
        )
        basis = SequenceRequestBasis(items)
        return ComputationResult.success(basis)