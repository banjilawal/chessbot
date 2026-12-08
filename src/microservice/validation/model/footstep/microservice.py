# src/exchange/service/validation/model/footstep/service.py

"""
Module: exchange.service.validation.model.footstep.service
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from domain import Footstep, FootstepBlueprint
from err import FootstepCarrierEmptyException, FootstepValidationServiceException
from exchange import FootstepValidationRequest
from microservice import ValidationMicroservice
from transit import FootstepCarrier, FootstepValidationDispatcher
from util import LoggingLevelRouter


class FootstepValidationService(ValidationMicroservice[Footstep]):
    """
    Role
        -   Service

    Responsibilities:
        1.  Extract either safe:
                -   Footstep
                _   FootstepBlueprint
            products from FootstepValidationService.

    Attributes:
        dispatcher: FootstepValidationDispatcher
        
    Provides:
        -   def extract_model(
                    request: FootstepValidationRequest
            ) -> ValidationResult[Footstep]
            
        -   def extract_blueprint(
                    request: FootstepValidationRequest
            ) -> ValidationResult[FootstepBlueprint]

    Super Class:
        ValidationService
    """
    
    def __init__(
            self,
            dispatcher: Optional[FootstepValidationDispatcher] | None = None,
    ):
        """
        Args:
            dispatcher: Optional[FootstepValidationDispatcher]
        """
        super().__init__(dispatcher=dispatcher or FootstepValidationDispatcher())
    
    @property
    def dispatcher(self) -> FootstepValidationDispatcher:
        return cast(FootstepValidationDispatcher, super().dispatcher)
    

    @LoggingLevelRouter.monitor
    def extract_model(self, request: FootstepValidationRequest) -> ValidationResult[Footstep]:
        """
        Extract an Footstep safe to use.

        Action:
            1.  Send an exception chain in the ValidationResult if the dispatcher
                fails.
            2.  Otherwise, extract the Footstep from the result then send it to the client.
        Args:
            request: FootstepValidationRequest
        Result:
            ValidationResult[Footstep]
        Raises:
            FootstepValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_model"
        
        # --- Handoff the request for assignment to a worker. ---#
        result = self.dispatcher.execute(request)
        
        # Handle the case that safety is not certified.
        if result.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                FootstepValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=FootstepValidationServiceException.MSG,
                    err_code=FootstepValidationServiceException.ERR_CODE,
                    ex=result.exception,
                )
            )
        # --- Cast the payload for additional processing. ---#
        carrier = cast(FootstepCarrier, result.payload)
        
        # Handle the case that the carrier has the wrong product.
        if not carrier.has_concrete_item:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                FootstepValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=FootstepValidationServiceException.MSG,
                    err_code=FootstepValidationServiceException.ERR_CODE,
                    ex=FootstepCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=FootstepCarrierEmptyException.MSG,
                        err_code=FootstepCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        # --- Send the work product. ---#
        model = cast(Footstep, carrier.entity)
        return ValidationResult.success(model)
    
    @LoggingLevelRouter.monitor
    def extract_blueprint(
            self,
            request: FootstepValidationRequest,
    ) -> ValidationResult[FootstepBlueprint]:
        """
        Extract an FootstepBlueprint safe to use.

        Action:
            1.  Send an exception chain in the ValidationResult if the dispatcher
                fails.
            2.  Otherwise, extract the FootstepBlueprint from the result then send it
                to the client.
        Args:
            request: FootstepValidationRequest
        Result:
            ValidationResult[FootstepBlueprint]
        Raises:
            FootstepValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_model"
        
        # --- Handoff the request for assignment to a worker. ---#
        result = self.dispatcher.execute(request)
        
        # Handle the case that safety is not certified.
        if result.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                FootstepValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=FootstepValidationServiceException.MSG,
                    err_code=FootstepValidationServiceException.ERR_CODE,
                    ex=result.exception,
                )
            )
        # --- Cast the payload for additional processing. ---#
        carrier = cast(FootstepCarrier, result.payload)
        
        # Handle the case that the carrier has the wrong product.
        if not carrier.has_blueprint:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                FootstepValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=FootstepValidationServiceException.MSG,
                    err_code=FootstepValidationServiceException.ERR_CODE,
                    ex=FootstepCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=FootstepCarrierEmptyException.MSG,
                        err_code=FootstepCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        # --- Send the work product. ---#
        blueprint = cast(FootstepBlueprint, carrier.entity)
        return ValidationResult.success(blueprint)