# src/artifact/response/insertion/model/game/response.py

"""
Module: artifact.response.insertion.model.game.response
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ModelInsertionResponse, ResponseState, InsertionResult
from exchange import Request, GameInsertionRequest
from domain import Game, GameBlueprint
from transit import GameCarrier


class GameInsertionResponse(ModelInsertionResponse[Game]):
    """
    Role:
        -   Persistence

    Responsibilities:
        1.  Capture a Game insertion request-response cycle's data and state.

    Attributes:
        result: InsertionResult[GameCarrier],
        request: GameInsertionRequest
        exception: Optional[Exception]

    Provides:
        -   def valid_model() -> Optional[Game]
        -   def valid_blueprint() -> Optional[GameBlueprint]

        -   def success(
                    request: Request,
                    result: InsertionResult[GameCarrier],
            ) -> GameInsertionResponse

        -   def failure(
                    request: Request,
                    result: InsertionResult[GameCarrier],
                    exception: Exception,
            ) -> GameInsertionResponse
            
    Super Class:
        ModelInsertionResponse
    """
    def __init__(
            self,
            state: ResponseState,
            result: InsertionResult,
            request: GameInsertionRequest,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            state: ResponseState
            result: InsertionResult,
            request: GameInsertionRequest
            exception: Optional[Exception]
        """
        super().__init__(
            state=state,
            result=result,
            request=request,
            exception=exception or result.exception,
        )
        
    @property
    def request(self) -> GameInsertionRequest:
        return cast(GameInsertionRequest, super().request)
    
    @property
    def valid_model(self) -> Optional[Game]:
        # Handle the case where the insertion failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(GameCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, GameCarrier)
        ):
            return None
        # Handle the case where there is no model in the carrier.
        if not carrier.has_concrete_item:
            return None
        # --- Extract the model. ---#
        model = cast(Game, carrier.entity)
        # Handle the case where the model is null or the wrong type.
        if (
            model is None or
            not isinstance(model, Game)
        ):
            return None
        # Finally send the success result.
        return model
    
    @property
    def valid_blueprint(self) -> Optional[GameBlueprint]:
        # Handle the case where the insertion failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(GameCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, GameCarrier)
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
                not isinstance(blueprint, GameBlueprint)
        ):
            return None
        # Finally send the success result.
        return blueprint
    
    @classmethod
    def success(
            cls,
            request: Request,
            result: InsertionResult,
    ) -> GameInsertionResponse:
        
        # Downcast the request into a GameInsertionRequest.
        insertion_request = cast(
            GameInsertionRequest,
            request,
        )
        # Send a success Response using the cast.
        return cls(
            result=result,
            request=insertion_request,
            state=ResponseState.SUCCESS,
        )
    
    @classmethod
    def failure(
            cls,
            request: Request,
            result: InsertionResult,
            exception: Exception,
    ) -> GameInsertionResponse:
        
        # Downcast the request into a GameInsertionRequest.
        insertion_request = cast(
            GameInsertionRequest,
            request,
        )
        # Send a failure Response using the cast.
        return cls(
            result=result,
            exception=exception,
            request=insertion_request,
            state=ResponseState.FAILURE,
        )