# src/microservice/validation/model/scalar/microservice.py

"""
Module: microservice.validation.model.scalar.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from domain import Scalar, ScalarBlueprint
from err import ScalarValidationServiceException
from microservice import ModelValidationService
from production import ScalarBlueprintExtractor, ScalarExtractor
from request import ScalarValidationRequest
from util import LoggingLevelRouter


class ScalarValidationService(
    ModelValidationService[
        Scalar
    ]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe Scalar or ScalarBlueprint which can be used directly.

    Attributes:
        concrete_extractor: ScalarExtractor
        blueprint_extractor: ScalarBlueprintExtractor

    Provides:
        -   def extract_concrete_item(
                    request: ScalarValidationRequest
            ) -> ValidationResult[Scalar]
            
        -   def extract_blueprint(
                    request: ScalarValidationRequest
            ) -> ValidationResult[ScalarBlueprint]

    Super Class:
        ModelValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: Optional[ScalarExtractor] | None = None,
            blueprint_extractor: Optional[ScalarBlueprintExtractor] | None = None,
    ):
        """
        Args:
            concrete_extractor: Optional[ScalarExtractor]
            blueprint_extractor: Optional[ScalarBlueprintExtractor]
        """
        super().__init__(
            concrete_extractor=concrete_extractor or ScalarExtractor(),
            blueprint_extractor=blueprint_extractor or ScalarBlueprintExtractor(),
        )
        
    @property
    def concrete_extractor(self) -> ScalarExtractor:
        return cast(ScalarExtractor, super().concrete_extractor)
    
    @property
    def blueprint_extractor(self) -> ScalarBlueprintExtractor:
        return cast(ScalarBlueprintExtractor, super().blueprint_extractor)

    @LoggingLevelRouter.monitor
    def extract_concrete_item(
            self,
            request: ScalarValidationRequest,
    ) -> ValidationResult[Scalar]:
        """
        Extract a safe Scalar which a client directly uses.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a product in the success result.
        Args:
            request: ScalarValidationRequest
        Result:
            ValidationResult[Scalar]
        Raises:
            ScalarValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.concrete_extractor.execute(request)
        
        # Handle the case where the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                ScalarValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ScalarValidationServiceException.MSG,
                    err_code=ScalarValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- SEND_THE_WORK_PRODUCT ---#
        concrete_item = cast(Scalar, validation.payload)
        return ValidationResult.success(concrete_item)
        
    @LoggingLevelRouter.monitor
    def extract_blueprint(
            self,
            request: ScalarValidationRequest,
    ) -> ValidationResult[ScalarBlueprint]:
        """
        Extract a safe ScalarBlueprint for a Builder.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a blueprint in the success result.
        Args:
            request: ScalarValidationRequest
        Result:
            ValidationResult[ScalarBlueprint]
        Raises:
            ScalarValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.blueprint_extractor.execute(request)
        
        # Handle the case where the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                ScalarValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ScalarValidationServiceException.MSG,
                    err_code=ScalarValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- SEND_THE_WORK_PRODUCT ---#
        blueprint = cast(ScalarBlueprint, validation.payload)
        return ValidationResult.success(blueprint)