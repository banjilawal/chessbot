# src/artifact/response/insertion/model/footstep/response.py

"""
Module: artifact.response.insertion.model.footstep.response
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ModelInsertionResponse, ResponseState, InsertionResult
from exchange import Request, FootstepInsertionRequest
from domain import Footstep, FootstepBlueprint
from transit import FootstepCarrier


class FootstepInsertionResponse(
    ModelInsertionResponse[Footstep]
):
    """
    Role:
        -   Persistence

    Responsibilities:
        1.  Capture a Footstep insertion request-response cycle's data and state.

    Attributes:
        state: ResponseState
        result: InsertionResult[FootstepCarrier]
        request: FootstepInsertionRequest
        exception: Optional[Exception]

    Provides:
        -   def valid_model() -> Optional[Coord]
        -   def valid_blueprint() -> Optional[FootstepBlueprint]

        -   def success(
                    request: Request,
                    result: InsertionResult[FootstepCarrier],
            ) -> FootstepInsertionResponse

        -   def failure(
                    request: Request,
                    result: InsertionResult[FootstepCarrier],
                    exception: Exception,
            ) -> FootstepInsertionResponse
            
    Super Class:
        ModelInsertionResponse
    """
    
    def __init__(
            self,
            state: ResponseState,
            result: InsertionResult,
            request: FootstepInsertionRequest,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            state: ResponseState
            result: InsertionResult[FootstepCarrier]
            request: FootstepInsertionRequest
            exception: Optional[Exception]
        """
        super().__init__(
            state=state,
            result=result,
            request=request,
            exception=exception or result.exception,
        )
    
    @property
    def request(self) -> FootstepInsertionRequest:
        return cast(FootstepInsertionRequest, super().request)
    
    @property
    def valid_model(self) -> Optional[Footstep]:
        # Handle the case where the insertion failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(FootstepCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, FootstepCarrier)
        ):
            return None
        # Handle the case where there is no model in the carrier.
        if not carrier.has_concrete_item:
            return None
        # --- Extract the model. ---#
        model = cast(Footstep, carrier.entity)
        # Handle the case where the model is null or the wrong type.
        if (
                model is None or
                not isinstance(model, Footstep)
        ):
            return None
        # Finally send the success result.
        return model
    
    @property
    def valid_blueprint(self) -> Optional[FootstepBlueprint]:
        # Handle the case where the insertion failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(FootstepCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, FootstepCarrier)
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
                not isinstance(blueprint, FootstepBlueprint)
        ):
            return None
        # Finally send the success result.
        return blueprint
    
    @classmethod
    def success(
            cls,
            request: Request,
            result: InsertionResult,
    ) -> FootstepInsertionResponse:
        # Downcast the request into a FootstepInsertionRequest.
        insertion_request = cast(
            FootstepInsertionRequest,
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
    ) -> FootstepInsertionResponse:
        # Downcast the request into a FootstepInsertionRequest.
        insertion_request = cast(
            FootstepInsertionRequest,
            request,
        )
        # Send a failure Response using the cast.
        return cls(
            result=result,
            exception=exception,
            request=insertion_request,
            state=ResponseState.FAILURE,
        )