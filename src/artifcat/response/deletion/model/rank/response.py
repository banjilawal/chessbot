# src/artifact/response/deletion/model/rank/response.py

"""
Module: artifact.response.deletion.model.rank.response
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ModelDeletionResponse, ResponseState, DeletionResult
from exchange import Request, RankDeletionRequest
from domain import Rank, RankBlueprint
from transit import RankCarrier


class RankDeletionResponse(ModelDeletionResponse[Rank]):
    """
    Role:
        -   Persistence

    Responsibilities:
        1.  Capture a Rank deletion request-response cycle's data and state.

    Attributes:
        result: DeletionResult[RankCarrier],
        request: RankDeletionRequest
        exception: Optional[Exception]

    Provides:
        -   def valid_model() -> Optional[Rank]
        -   def valid_blueprint() -> Optional[RankBlueprint]

        -   def success(
                    request: Request,
                    result: DeletionResult[RankCarrier],
            ) -> RankDeletionResponse

        -   def failure(
                    request: Request,
                    result: DeletionResult[RankCarrier],
                    exception: Exception,
            ) -> RankDeletionResponse
            
    Super Class:
        ModelDeletionResponse
    """
    def __init__(
            self,
            state: ResponseState,
            result: DeletionResult,
            request: RankDeletionRequest,
            exception: Optional[Exception] | None = None,
    ):
        """
        Args:
            state: ResponseState
            result: DeletionResult,
            request: RankDeletionRequest
            exception: Optional[Exception]
        """
        super().__init__(
            state=state,
            result=result,
            request=request,
            exception=exception or result.exception,
        )
        
    @property
    def request(self) -> RankDeletionRequest:
        return cast(RankDeletionRequest, super().request)
    
    @property
    def valid_model(self) -> Optional[Rank]:
        # Handle the case where the deletion failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(RankCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, RankCarrier)
        ):
            return None
        # Handle the case where there is no model in the carrier.
        if not carrier.has_concrete_item:
            return None
        # --- Extract the model. ---#
        model = cast(Rank, carrier.entity)
        # Handle the case where the model is null or the wrong type.
        if (
            model is None or
            not isinstance(model, Rank)
        ):
            return None
        # Finally send the success result.
        return model
    
    @property
    def valid_blueprint(self) -> Optional[RankBlueprint]:
        # Handle the case where the deletion failed.
        if self.result.is_failure:
            return None
        # --- Otherwise extract the carrier for additional processing. ---#
        carrier = cast(RankCarrier, self.result.payload)
        
        # Handle the case where the carrier is null or the wrong type.
        if (
                carrier is None or
                not isinstance(carrier, RankCarrier)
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
                not isinstance(blueprint, RankBlueprint)
        ):
            return None
        # Finally send the success result.
        return blueprint
    
    @classmethod
    def success(
            cls,
            request: Request,
            result: DeletionResult,
    ) -> RankDeletionResponse:
        
        # Downcast the request into a RankDeletionRequest.
        deletion_request = cast(
            RankDeletionRequest,
            request,
        )
        # Send a success Response using the cast.
        return cls(
            result=result,
            request=deletion_request,
            state=ResponseState.SUCCESS,
        )
    
    @classmethod
    def failure(
            cls,
            request: Request,
            result: DeletionResult,
            exception: Exception,
    ) -> RankDeletionResponse:
        
        # Downcast the request into a RankDeletionRequest.
        deletion_request = cast(
            RankDeletionRequest,
            request,
        )
        # Send a failure Response using the cast.
        return cls(
            result=result,
            exception=exception,
            request=deletion_request,
            state=ResponseState.FAILURE,
        )