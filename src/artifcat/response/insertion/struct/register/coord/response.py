# src/artifact/response/insertion/struct/register/coord/response.py

"""
Module: artifact.response.insertion.struct.register.coord.response
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import RegisterInsertionResponse, ResponseState, InsertionResult
from exchange import Request, CoordRegisterInsertionRequest
from domain import CoordRegister, CoordRegisterBlueprint
from transit import CoordRegisterCarrier


class CoordRegisterInsertionResponse(
    RegisterInsertionResponse[CoordRegister]
):
    """
    Role:
        -   Persistence

    Responsibilities:
        1.  Capture a CoordRegister insertion request-response cycle's data and state.

    Attributes:
        state: ResponseState
        result: InsertionResult[CoordRegisterCarrier]
        request: CoordRegisterInsertionRequest
        exception: Optional[Exception]

    Provides:
        -   def valid_model() -> Optional[Coord]
        -   def valid_blueprint() -> Optional[CoordRegisterBlueprint]

        -   def success(
                    request: Request,
                    result: InsertionResult[CoordRegisterCarrier],
            ) -> CoordRegisterInsertionResponse

        -   def failure(
                    request: Request,
                    result: InsertionResult[CoordRegisterCarrier],
                    exception: Exception,
            ) -> CoordRegisterInsertionResponse
            
    Super Class:
        RegisterInsertionResponse
    """
    
    def __init__(
            self,
            state: ResponseState,
            result: InsertionResult,
            request: CoordRegisterInsertionRequest,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            state: ResponseState
            result: InsertionResult[CoordRegisterCarrier]
            request: CoordRegisterInsertionRequest
            exception: Optional[Exception]
        """
        super().__init__(
            state=state,
            result=result,
            request=request,
            exception=exception or result.exception,
        )
    
    @property
    def request(self) -> CoordRegisterInsertionRequest:
        return cast(CoordRegisterInsertionRequest, super().request)
    
    @property
    def valid_model(self) -> Optional[CoordRegister]:
        # Handle the case where the insertion failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(CoordRegisterCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, CoordRegisterCarrier)
        ):
            return None
        # Handle the case where there is no register in the carrier.
        if not carrier.has_concrete_item:
            return None
        # --- Extract the register. ---#
        register = cast(CoordRegister, carrier.entity)
        # Handle the case where the register is null or the wrong type.
        if (
                register is None or
                not isinstance(register, CoordRegister)
        ):
            return None
        # Finally send the success result.
        return register
    
    @property
    def valid_blueprint(self) -> Optional[CoordRegisterBlueprint]:
        # Handle the case where the insertion failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(CoordRegisterCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, CoordRegisterCarrier)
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
                not isinstance(blueprint, CoordRegisterBlueprint)
        ):
            return None
        # Finally send the success result.
        return blueprint
    
    @classmethod
    def success(
            cls,
            request: Request,
            result: InsertionResult,
    ) -> CoordRegisterInsertionResponse:
        # Downcast the request into a CoordRegisterInsertionRequest.
        insertion_request = cast(
            CoordRegisterInsertionRequest,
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
    ) -> CoordRegisterInsertionResponse:
        # Downcast the request into a CoordRegisterInsertionRequest.
        insertion_request = cast(
            CoordRegisterInsertionRequest,
            request,
        )
        # Send a failure Response using the cast.
        return cls(
            result=result,
            exception=exception,
            request=insertion_request,
            state=ResponseState.FAILURE,
        )