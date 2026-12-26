# src/artifact/response/deletion/model/board/response.py

"""
Module: artifact.response.deletion.model.board.response
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ModelDeletionResponse, ResponseState, DeletionResult
from exchange import Request, BoardDeletionRequest
from domain import Board, BoardBlueprint
from transit import BoardCarrier


class BoardDeletionResponse(ModelDeletionResponse[Board]):
    """
    Role:
        -   Persistence

    Responsibilities:
        1.  Capture a Board deletion request-response cycle's data and state.

    Attributes:
        result: DeletionResult[BoardCarrier],
        request: BoardDeletionRequest
        exception: Optional[Exception]

    Provides:
        -   def valid_model() -> Optional[Board]
        -   def valid_blueprint() -> Optional[BoardBlueprint]

        -   def success(
                    request: Request,
                    result: DeletionResult[BoardCarrier],
            ) -> BoardDeletionResponse

        -   def failure(
                    request: Request,
                    result: DeletionResult[BoardCarrier],
                    exception: Exception,
            ) -> BoardDeletionResponse
            
    Super Class:
        ModelDeletionResponse
    """
    def __init__(
            self,
            state: ResponseState,
            result: DeletionResult,
            request: BoardDeletionRequest,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            state: ResponseState
            result: DeletionResult,
            request: BoardDeletionRequest
            exception: Optional[Exception]
        """
        super().__init__(
            state=state,
            result=result,
            request=request,
            exception=exception or result.exception,
        )
        
    @property
    def request(self) -> BoardDeletionRequest:
        return cast(BoardDeletionRequest, super().request)
    
    @property
    def valid_model(self) -> Optional[Board]:
        # Handle the case where the deletion failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(BoardCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, BoardCarrier)
        ):
            return None
        # Handle the case where there is no model in the carrier.
        if not carrier.has_concrete_item:
            return None
        # --- Extract the model. ---#
        model = cast(Board, carrier.entity)
        # Handle the case where the model is null or the wrong type.
        if (
            model is None or
            not isinstance(model, Board)
        ):
            return None
        # Finally send the success result.
        return model
    
    @property
    def valid_blueprint(self) -> Optional[BoardBlueprint]:
        # Handle the case where the deletion failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(BoardCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, BoardCarrier)
        ):
            return None
        # Handle the case where there is no blueprint in the carrier.
        if not carrier.has_blueprint:
            return None
        # --- Extract the blueprint. ---#
        blueprint = carrier.extract_blueprint()
        # Handle the case where the blueprint is null or the wrong type.
        if (
                blueprint is None or
                not isinstance(blueprint, BoardBlueprint)
        ):
            return None
        # Finally send the success result.
        return blueprint
    
    @classmethod
    def success(
            cls,
            request: Request,
            result: DeletionResult,
    ) -> BoardDeletionResponse:
        
        # Downcast the request into a BoardDeletionRequest.
        deletion_request = cast(
            BoardDeletionRequest,
            request,
        )
        # Send a success Response using the cast.
        return cls(
            result=result,
            request=deletion_request,
            state=ResponseState.SUCCESS,
        )
    
    @classmethod
    def failure(
            cls,
            request: Request,
            result: DeletionResult,
            exception: Exception,
    ) -> BoardDeletionResponse:
        
        # Downcast the request into a BoardDeletionRequest.
        deletion_request = cast(
            BoardDeletionRequest,
            request,
        )
        # Send a failure Response using the cast.
        return cls(
            result=result,
            exception=exception,
            request=deletion_request,
            state=ResponseState.FAILURE,
        )