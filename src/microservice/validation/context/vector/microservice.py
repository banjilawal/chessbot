# src/microservice/validation/context/vector/microservice.py

"""
Module: microservice.validation.context.vector.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from domain import VectorContext, VectorContextBlueprint
from err import VectorContextValidationServiceException
from microservice import ContextValidationService
from production import VectorContextBlueprintExtractor, VectorContextExtractor
from request import VectorContextValidationRequest
from util import LoggingLevelRouter


class VectorContextValidationService(
    ContextValidationService[
        VectorContext
    ]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe VectorContext or VectorContextBlueprint which can be used directly.

    Attributes:
        concrete_extractor: VectorContextExtractor
        blueprint_extractor: VectorContextBlueprintExtractor

    Provides:
        -   def extract_concrete_item(
                    request: VectorContextValidationRequest
            ) -> ValidationResult[VectorContext]
            
        -   def extract_blueprint(
                    request: VectorContextValidationRequest
            ) -> ValidationResult[VectorContextBlueprint]

    Super Class:
        ContextValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: Optional[VectorContextExtractor] | None = None,
            blueprint_extractor: Optional[VectorContextBlueprintExtractor] | None = None,
    ):
        """
        Args:
            concrete_extractor: Optional[VectorContextExtractor]
            blueprint_extractor: Optional[VectorContextBlueprintExtractor]
        """
        super().__init__(
            concrete_extractor=concrete_extractor or VectorContextExtractor(),
            blueprint_extractor=blueprint_extractor or VectorContextBlueprintExtractor(),
        )
        
    @property
    def concrete_extractor(self) -> VectorContextExtractor:
        return cast(VectorContextExtractor, super().concrete_extractor)
    
    @property
    def blueprint_extractor(self) -> VectorContextBlueprintExtractor:
        return cast(VectorContextBlueprintExtractor, super().blueprint_extractor)

    @LoggingLevelRouter.monitor
    def extract_concrete_item(
            self,
            request: VectorContextValidationRequest,
    ) -> ValidationResult[VectorContext]:
        """
        Extract a safe VectorContext which a client directly uses.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a product in the success result.
        Args:
            request: VectorContextValidationRequest
        Result:
            ValidationResult[VectorContext]
        Raises:
            VectorContextValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the ContextExtractor. ---#
        validation = self.concrete_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorContextValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorContextValidationServiceException.MSG,
                    err_code=VectorContextValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        concrete_item = cast(VectorContext, validation.payload)
        return ValidationResult.success(concrete_item)
        
    @LoggingLevelRouter.monitor
    def extract_blueprint(
            self,
            request: VectorContextValidationRequest,
    ) -> ValidationResult[VectorContextBlueprint]:
        """
        Extract a safe VectorContextBlueprint for a Builder.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a blueprint in the success result.
        Args:
            request: VectorContextValidationRequest
        Result:
            ValidationResult[VectorContextBlueprint]
        Raises:
            VectorContextValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_blueprint"
        
        # --- Handoff the request to the ContextExtractor. ---#
        validation = self.blueprint_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorContextValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorContextValidationServiceException.MSG,
                    err_code=VectorContextValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        blueprint = cast(VectorContextBlueprint, validation.payload)
        return ValidationResult.success(blueprint)