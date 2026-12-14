# src/artifact/response/fabrication/model/vector/response.py

"""
Module: artifact.response.fabrication.model.vector.response
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import BuildResult, ModelBuildResponse, ResponseState
from domain import Vector
from exchange import Request, VectorBuildRequest
from transit import VectorCarrier


class VectorBuildResponse(ModelBuildResponse[VectorBuildRequest]):
    """
    Role
        -   Persistence

    Responsibilities:
        1.  Capture the outcome of a VectorBuild transaction.

    Attributes:
        request: VectorBuildRequest
        model: Optional[Vector]
        carrier: Optional[VectorCarrier]

        is_success: bool
        is_failure: bool

    Provides:
        -   def success(result: BuildResult, request: Request) -> VectorBuildResponse
        -   def failure(request: Request, exception: Exception) -> VectorBuildResponse

    Super Class:
        ModelBuildResponse
    """
    
    def __init__(
            self,
            state: ResponseState,
            request: VectorBuildRequest,
            result: Optional[BuildResult] | None = None,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            state: ResponseState
            result: BuildResult
            request: VectorBuildRequest
            exception: Optional[Exception]
        """
        super().__init__(
            state=state,
            result=result,
            request=request,
            exception=exception,
        )
        
    @property
    def result(self) -> Optional[BuildResult]:
        return cast(BuildResult, super().result)
        
    @property
    def request(self) -> VectorBuildRequest:
        return cast(VectorBuildRequest, super().request)
    
    @property
    def is_success(self) -> bool:
        return (
                super().is_success and
                self.model is not None and
                isinstance(self.model, Vector)
        )
    
    @property
    def is_failure(self) -> bool:
        return not self.is_success
    
    @property
    def model(self) -> Optional[Vector]:
        carrier = self.carrier
        if carrier is None:
            return None
        model = cast(Vector, carrier.entity)
        return model
    
    @property
    def carrier(self) -> Optional[VectorCarrier]:
        result = self.result
        if (
            result is None or
            not isinstance(result, BuildResult)
        ):
            return None
        carrier = cast(VectorCarrier, result.payload)
        if (
            carrier is None or
            carrier.is_empty or
            not carrier.has_concrete_item
        ):
            return None
        return carrier
        
    @classmethod
    def success(cls, result: BuildResult, request: Request) -> VectorBuildResponse:
        req = cast(VectorBuildRequest, request)
        return cls(
            request=req,
            result=result,
            state=ResponseState.SUCCESS,
        )
    
    @classmethod
    def failure(cls, request: Request, exception: Exception) -> VectorBuildResponse:
        req = cast(VectorBuildRequest, request)
        return cls(
            request=req,
            exception=exception,
            state=ResponseState.FAILURE,
        )