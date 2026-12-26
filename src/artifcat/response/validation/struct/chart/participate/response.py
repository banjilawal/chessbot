# src/artifact/response/validation/struct/chart/participate/response.py

"""
Module: artifact.response.validation.struct.chart.participate.response
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ChartValidationResponse, ResponseState, ValidationResult
from exchange import Request, FootstepValidationRequest
from domain import Participation, ParticipationBlueprint
from transit import ParticipationCarrier


class ParticipationValidationResponse(
    ChartValidationResponse[Participation]
):
    """
    Role:
        -   Persistence

    Responsibilities:
        1.  Capture a Participation validation request-response cycle's data and state.

    Attributes:
        state: ResponseState
        result: ValidationResult[ParticipationCarrier]
        request: ParticipationValidationRequest
        exception: Optional[Exception]

    Provides:
        -   def valid_model() -> Optional[Token]
        -   def valid_blueprint() -> Optional[ParticipationBlueprint]

        -   def success(
                    request: Request,
                    result: ValidationResult[ParticipationCarrier],
            ) -> ParticipationValidationResponse

        -   def failure(
                    request: Request,
                    result: ValidationResult[ParticipationCarrier],
                    exception: Exception,
            ) -> ParticipationValidationResponse
            
    Super Class:
        ChartValidationResponse
    """
    
    def __init__(
            self,
            state: ResponseState,
            result: ValidationResult,
            request: FootstepValidationRequest,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            state: ResponseState
            result: ValidationResult[ParticipationCarrier]
            request: ParticipationValidationRequest
            exception: Optional[Exception]
        """
        super().__init__(
            state=state,
            result=result,
            request=request,
            exception=exception or result.exception,
        )
    
    @property
    def request(self) -> FootstepValidationRequest:
        return cast(FootstepValidationRequest, super().request)
    
    @property
    def valid_model(self) -> Optional[Participation]:
        # Handle the case where the validation failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(ParticipationCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, ParticipationCarrier)
        ):
            return None
        # Handle the case where there is no chart in the carrier.
        if not carrier.has_concrete_item:
            return None
        # --- Extract the chart. ---#
        chart = cast(Participation, carrier.entity)
        # Handle the case where the chart is null or the wrong type.
        if (
                chart is None or
                not isinstance(chart, Participation)
        ):
            return None
        # Finally send the success result.
        return chart
    
    @property
    def valid_blueprint(self) -> Optional[ParticipationBlueprint]:
        # Handle the case where the validation failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(ParticipationCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, ParticipationCarrier)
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
                not isinstance(blueprint, ParticipationBlueprint)
        ):
            return None
        # Finally send the success result.
        return blueprint
    
    @classmethod
    def success(
            cls,
            request: Request,
            result: ValidationResult,
    ) -> ParticipationValidationResponse:
        # Downcast the request into a ParticipationValidationRequest.
        validation_request = cast(
            FootstepValidationRequest,
            request,
        )
        # Send a success Response using the cast.
        return cls(
            result=result,
            request=validation_request,
            state=ResponseState.SUCCESS,
        )
    
    @classmethod
    def failure(
            cls,
            request: Request,
            result: ValidationResult,
            exception: Exception,
    ) -> ParticipationValidationResponse:
        # Downcast the request into a ParticipationValidationRequest.
        validation_request = cast(
            FootstepValidationRequest,
            request,
        )
        # Send a failure Response using the cast.
        return cls(
            result=result,
            exception=exception,
            request=validation_request,
            state=ResponseState.FAILURE,
        )