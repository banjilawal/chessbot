# src/artifact/response/search/model/footstep/response.py

"""
Module: artifact.response.search.model.footstep.response
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ModelSearchResponse, ResponseState, SearchResult
from exchange import Request, FootstepSearchRequest
from domain import Footstep, FootstepBlueprint
from transit import FootstepCarrier


class FootstepSearchResponse(
    ModelSearchResponse[Footstep]
):
    """
    Role:
        -   Persistence

    Responsibilities:
        1.  Capture a Footstep search request-response cycle's data and state.

    Attributes:
        state: ResponseState
        result: SearchResult[FootstepCarrier]
        request: FootstepSearchRequest
        exception: Optional[Exception]

    Provides:
        -   def valid_model() -> Optional[Coord]
        -   def valid_blueprint() -> Optional[FootstepBlueprint]

        -   def success(
                    request: Request,
                    result: SearchResult[FootstepCarrier],
            ) -> FootstepSearchResponse

        -   def failure(
                    request: Request,
                    result: SearchResult[FootstepCarrier],
                    exception: Exception,
            ) -> FootstepSearchResponse
            
    Super Class:
        ModelSearchResponse
    """
    
    def __init__(
            self,
            state: ResponseState,
            result: SearchResult,
            request: FootstepSearchRequest,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            state: ResponseState
            result: SearchResult[FootstepCarrier]
            request: FootstepSearchRequest
            exception: Optional[Exception]
        """
        super().__init__(
            state=state,
            result=result,
            request=request,
            exception=exception or result.exception,
        )
    
    @property
    def request(self) -> FootstepSearchRequest:
        return cast(FootstepSearchRequest, super().request)
    
    @property
    def valid_model(self) -> Optional[Footstep]:
        # Handle the case where the search failed.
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
        # Handle the case where the search failed.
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
            result: SearchResult,
    ) -> FootstepSearchResponse:
        # Downcast the request into a FootstepSearchRequest.
        search_request = cast(
            FootstepSearchRequest,
            request,
        )
        # Send a success Response using the cast.
        return cls(
            result=result,
            request=search_request,
            state=ResponseState.SUCCESS,
        )
    
    @classmethod
    def failure(
            cls,
            request: Request,
            result: SearchResult,
            exception: Exception,
    ) -> FootstepSearchResponse:
        # Downcast the request into a FootstepSearchRequest.
        search_request = cast(
            FootstepSearchRequest,
            request,
        )
        # Send a failure Response using the cast.
        return cls(
            result=result,
            exception=exception,
            request=search_request,
            state=ResponseState.FAILURE,
        )