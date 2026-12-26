# src/artifact/response/search/struct/register/vector/response.py

"""
Module: artifact.response.search.struct.register.vector.response
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import RegisterSearchResponse, ResponseState, SearchResult
from exchange import Request, VectorRegisterSearchRequest
from domain import VectorRegister, VectorRegisterBlueprint
from transit import VectorRegisterCarrier


class VectorRegisterSearchResponse(
    RegisterSearchResponse[VectorRegister]
):
    """
    Role:
        -   Persistence

    Responsibilities:
        1.  Capture a VectorRegister search request-response cycle's data and state.

    Attributes:
        state: ResponseState
        result: SearchResult[VectorRegisterCarrier]
        request: VectorRegisterSearchRequest
        exception: Optional[Exception]

    Provides:
        -   def valid_model() -> Optional[Vector]
        -   def valid_blueprint() -> Optional[VectorRegisterBlueprint]

        -   def success(
                    request: Request,
                    result: SearchResult[VectorRegisterCarrier],
            ) -> VectorRegisterSearchResponse

        -   def failure(
                    request: Request,
                    result: SearchResult[VectorRegisterCarrier],
                    exception: Exception,
            ) -> VectorRegisterSearchResponse
            
    Super Class:
        RegisterSearchResponse
    """
    
    def __init__(
            self,
            state: ResponseState,
            result: SearchResult,
            request: VectorRegisterSearchRequest,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            state: ResponseState
            result: SearchResult[VectorRegisterCarrier]
            request: VectorRegisterSearchRequest
            exception: Optional[Exception]
        """
        super().__init__(
            state=state,
            result=result,
            request=request,
            exception=exception or result.exception,
        )
    
    @property
    def request(self) -> VectorRegisterSearchRequest:
        return cast(VectorRegisterSearchRequest, super().request)
    
    @property
    def valid_model(self) -> Optional[VectorRegister]:
        # Handle the case where the search failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(VectorRegisterCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, VectorRegisterCarrier)
        ):
            return None
        # Handle the case where there is no register in the carrier.
        if not carrier.has_concrete_item:
            return None
        # --- Extract the register. ---#
        register = cast(VectorRegister, carrier.entity)
        # Handle the case where the register is null or the wrong type.
        if (
                register is None or
                not isinstance(register, VectorRegister)
        ):
            return None
        # Finally send the success result.
        return register
    
    @property
    def valid_blueprint(self) -> Optional[VectorRegisterBlueprint]:
        # Handle the case where the search failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(VectorRegisterCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, VectorRegisterCarrier)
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
                not isinstance(blueprint, VectorRegisterBlueprint)
        ):
            return None
        # Finally send the success result.
        return blueprint
    
    @classmethod
    def success(
            cls,
            request: Request,
            result: SearchResult,
    ) -> VectorRegisterSearchResponse:
        # Downcast the request into a VectorRegisterSearchRequest.
        search_request = cast(
            VectorRegisterSearchRequest,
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
    ) -> VectorRegisterSearchResponse:
        # Downcast the request into a VectorRegisterSearchRequest.
        search_request = cast(
            VectorRegisterSearchRequest,
            request,
        )
        # Send a failure Response using the cast.
        return cls(
            result=result,
            exception=exception,
            request=search_request,
            state=ResponseState.FAILURE,
        )