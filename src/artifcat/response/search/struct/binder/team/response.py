# src/artifact/response/search/struct/binder/team/response.py

"""
Module: artifact.response.search.struct.binder.team.response
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import BinderSearchResponse, ResponseState, SearchResult
from exchange import Request, TeamBinderSearchRequest
from domain import TeamBinder, TeamBinderBlueprint
from transit import TeamBinderCarrier


class TeamBinderSearchResponse(
    BinderSearchResponse[TeamBinder]
):
    """
    Role:
        -   Persistence

    Responsibilities:
        1.  Capture a TeamBinder search request-response cycle's data and state.

    Attributes:
        state: ResponseState
        result: SearchResult[TeamBinderCarrier]
        request: TeamBinderSearchRequest
        exception: Optional[Exception]

    Provides:
        -   def valid_model() -> Optional[Team]
        -   def valid_blueprint() -> Optional[TeamBinderBlueprint]

        -   def success(
                    request: Request,
                    result: SearchResult[TeamBinderCarrier],
            ) -> TeamBinderSearchResponse

        -   def failure(
                    request: Request,
                    result: SearchResult[TeamBinderCarrier],
                    exception: Exception,
            ) -> TeamBinderSearchResponse
            
    Super Class:
        BinderSearchResponse
    """
    
    def __init__(
            self,
            state: ResponseState,
            result: SearchResult,
            request: TeamBinderSearchRequest,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            state: ResponseState
            result: SearchResult[TeamBinderCarrier]
            request: TeamBinderSearchRequest
            exception: Optional[Exception]
        """
        super().__init__(
            state=state,
            result=result,
            request=request,
            exception=exception or result.exception,
        )
    
    @property
    def request(self) -> TeamBinderSearchRequest:
        return cast(TeamBinderSearchRequest, super().request)
    
    @property
    def valid_model(self) -> Optional[TeamBinder]:
        # Handle the case where the search failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(TeamBinderCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, TeamBinderCarrier)
        ):
            return None
        # Handle the case where there is no binder in the carrier.
        if not carrier.has_concrete_item:
            return None
        # --- Extract the binder. ---#
        binder = cast(TeamBinder, carrier.entity)
        # Handle the case where the binder is null or the wrong type.
        if (
                binder is None or
                not isinstance(binder, TeamBinder)
        ):
            return None
        # Finally send the success result.
        return binder
    
    @property
    def valid_blueprint(self) -> Optional[TeamBinderBlueprint]:
        # Handle the case where the search failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(TeamBinderCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, TeamBinderCarrier)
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
                not isinstance(blueprint, TeamBinderBlueprint)
        ):
            return None
        # Finally send the success result.
        return blueprint
    
    @classmethod
    def success(
            cls,
            request: Request,
            result: SearchResult,
    ) -> TeamBinderSearchResponse:
        # Downcast the request into a TeamBinderSearchRequest.
        search_request = cast(
            TeamBinderSearchRequest,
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
    ) -> TeamBinderSearchResponse:
        # Downcast the request into a TeamBinderSearchRequest.
        search_request = cast(
            TeamBinderSearchRequest,
            request,
        )
        # Send a failure Response using the cast.
        return cls(
            result=result,
            exception=exception,
            request=search_request,
            state=ResponseState.FAILURE,
        )