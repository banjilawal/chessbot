# src/artifact/response/insertion/struct/binder/team/response.py

"""
Module: artifact.response.insertion.struct.binder.team.response
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import BinderInsertionResponse, ResponseState, InsertionResult
from exchange import Request, TeamBinderInsertionRequest
from domain import TeamBinder, TeamBinderBlueprint
from transit import TeamBinderCarrier


class TeamBinderInsertionResponse(
    BinderInsertionResponse[TeamBinder]
):
    """
    Role:
        -   Persistence

    Responsibilities:
        1.  Capture a TeamBinder insertion request-response cycle's data and state.

    Attributes:
        state: ResponseState
        result: InsertionResult[TeamBinderCarrier]
        request: TeamBinderInsertionRequest
        exception: Optional[Exception]

    Provides:
        -   def valid_model() -> Optional[Team]
        -   def valid_blueprint() -> Optional[TeamBinderBlueprint]

        -   def success(
                    request: Request,
                    result: InsertionResult[TeamBinderCarrier],
            ) -> TeamBinderInsertionResponse

        -   def failure(
                    request: Request,
                    result: InsertionResult[TeamBinderCarrier],
                    exception: Exception,
            ) -> TeamBinderInsertionResponse
            
    Super Class:
        BinderInsertionResponse
    """
    
    def __init__(
            self,
            state: ResponseState,
            result: InsertionResult,
            request: TeamBinderInsertionRequest,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            state: ResponseState
            result: InsertionResult[TeamBinderCarrier]
            request: TeamBinderInsertionRequest
            exception: Optional[Exception]
        """
        super().__init__(
            state=state,
            result=result,
            request=request,
            exception=exception or result.exception,
        )
    
    @property
    def request(self) -> TeamBinderInsertionRequest:
        return cast(TeamBinderInsertionRequest, super().request)
    
    @property
    def valid_model(self) -> Optional[TeamBinder]:
        # Handle the case where the insertion failed.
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
        # Handle the case where the insertion failed.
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
            result: InsertionResult,
    ) -> TeamBinderInsertionResponse:
        # Downcast the request into a TeamBinderInsertionRequest.
        insertion_request = cast(
            TeamBinderInsertionRequest,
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
    ) -> TeamBinderInsertionResponse:
        # Downcast the request into a TeamBinderInsertionRequest.
        insertion_request = cast(
            TeamBinderInsertionRequest,
            request,
        )
        # Send a failure Response using the cast.
        return cls(
            result=result,
            exception=exception,
            request=insertion_request,
            state=ResponseState.FAILURE,
        )