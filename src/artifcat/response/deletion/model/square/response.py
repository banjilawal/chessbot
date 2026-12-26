# src/artifact/response/deletion/model/square/response.py

"""
Module: artifact.response.deletion.model.square.response
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ModelDeletionResponse, ResponseState, DeletionResult
from exchange import Request, SquareDeletionRequest
from domain import Square, SquareBlueprint
from transit import SquareCarrier


class SquareDeletionResponse(ModelDeletionResponse[Square]):
    """
    Role:
        -   Persistence

    Responsibilities:
        1.  Capture a Square deletion request-response cycle's data and state.

    Attributes:
        result: DeletionResult[SquareCarrier],
        request: SquareDeletionRequest
        exception: Optional[Exception]

    Provides:
        -   def valid_model() -> Optional[Square]
        -   def valid_blueprint() -> Optional[SquareBlueprint]

        -   def success(
                    request: Request,
                    result: DeletionResult[SquareCarrier],
            ) -> SquareDeletionResponse

        -   def failure(
                    request: Request,
                    result: DeletionResult[SquareCarrier],
                    exception: Exception,
            ) -> SquareDeletionResponse
            
    Super Class:
        ModelDeletionResponse
    """
    def __init__(
            self,
            state: ResponseState,
            result: DeletionResult,
            request: SquareDeletionRequest,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            state: ResponseState
            result: DeletionResult,
            request: SquareDeletionRequest
            exception: Optional[Exception]
        """
        super().__init__(
            state=state,
            result=result,
            request=request,
            exception=exception or result.exception,
        )
        
    @property
    def request(self) -> SquareDeletionRequest:
        return cast(SquareDeletionRequest, super().request)
    
    @property
    def valid_model(self) -> Optional[Square]:
        # Handle the case where the deletion failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(SquareCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, SquareCarrier)
        ):
            return None
        # Handle the case where there is no model in the carrier.
        if not carrier.has_concrete_item:
            return None
        # --- Extract the model. ---#
        model = cast(Square, carrier.entity)
        # Handle the case where the model is null or the wrong type.
        if (
            model is None or
            not isinstance(model, Square)
        ):
            return None
        # Finally send the success result.
        return model
    
    @property
    def valid_blueprint(self) -> Optional[SquareBlueprint]:
        # Handle the case where the deletion failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(SquareCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, SquareCarrier)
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
                not isinstance(blueprint, SquareBlueprint)
        ):
            return None
        # Finally send the success result.
        return blueprint
    
    @classmethod
    def success(
            cls,
            request: Request,
            result: DeletionResult,
    ) -> SquareDeletionResponse:
        
        # Downcast the request into a SquareDeletionRequest.
        deletion_request = cast(
            SquareDeletionRequest,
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
    ) -> SquareDeletionResponse:
        
        # Downcast the request into a SquareDeletionRequest.
        deletion_request = cast(
            SquareDeletionRequest,
            request,
        )
        # Send a failure Response using the cast.
        return cls(
            result=result,
            exception=exception,
            request=deletion_request,
            state=ResponseState.FAILURE,
        )