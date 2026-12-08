# src/artifact/response/validation/model/scalar/response.py

"""
Module: artifact.response.validation.model.scalar.response
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ModelValidationResponse, ResponseState, ValidationResult
from exchange import Request, ScalarValidationRequest
from domain import Scalar, ScalarBlueprint
from transit import ScalarCarrier


class ScalarValidationResponse(
    ModelValidationResponse[ScalarValidationRequest]
):
    """
    Role
        -   Persistence

    Responsibilities:
        1.  Capture the outcome of a ScalarValidation transaction.

    Attributes:
        request: ScalarValidationRequest
        result: Optional[ValidationResult]

        is_success: bool
        is_failure: bool

    Provides:
        -   def success(
                    result: ValidationResult,
                    request: ScalarValidationRequest,
            ) -> ValidationResponse:
            
        -   def failure(request: ValidationResult, exception: Exception) -> ValidationResponse

    Super Class:
        ModelValidationResponse
    """
    
    def __init__(
            self,
            state: ResponseState,
            request: ScalarValidationRequest,
            result: Optional[ValidationResult] | None = None,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            state: ResponseState
            request: ScalarValidationRequest
            result: Optional[ValidationResult]
            exception: Optional[Exception]
        """
        super().__init__(
            state=state,
            result=result,
            request=request,
            exception=exception,
        )
        
    @property
    def request(self) -> ScalarValidationRequest:
        return cast(ScalarValidationRequest, super().request)
    
    @property
    def valid_model(self) -> Optional[Scalar]:
        carrier = self.carrier
        if (
                carrier is None or
                not carrier.has_concrete_item or
                carrier.entity is None or
                not isinstance(carrier.entity, Scalar)
        ):
            return None
        # --- Extract the model. ---#
        model = cast(Scalar, carrier.entity)
        return model
    
    @property
    def valid_blueprint(self) -> Optional[ScalarBlueprint]:
        carrier = self.carrier
        if (
                carrier is None or
                not carrier.has_blueprint or
                carrier.entity is None or
                not isinstance(carrier.entity, ScalarBlueprint)
        ):
            return None
        # --- Extract the model. ---#
        blueprint = carrier.extract_blueprint()
        return blueprint
    
    @classmethod
    def success(cls, result: ValidationResult, request: Request) -> ScalarValidationResponse:
        req = cast(ScalarValidationRequest, request)
        return cls(
            request=req,
            result=result,
            state=ResponseState.SUCCESS,
        )
    
    @classmethod
    def failure(cls, request: Request, exception: Exception) -> ScalarValidationResponse:
        req = cast(ScalarValidationRequest, request)
        return cls(
            request=req,
            exception=exception,
            state=ResponseState.FAILURE,
        )
    
    @property
    def carrier(self) -> Optional[ScalarCarrier]:
        result = self.result
        if (
                result is None or
                not isinstance(result, ValidationResult)
        ):
            return None
        carrier = cast(ScalarCarrier, result.payload)
        if carrier is None or carrier.is_empty:
            return None
        return carrier