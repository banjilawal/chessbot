# src/microservice/validation/model/square/microservice.py

"""
Module: microservice.validation.model.square.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from domain import Square, SquareBlueprint
from err import SquareValidationServiceException
from microservice import ModelValidationService
from production import SquareBlueprintExtractor, SquareExtractor
from request import SquareValidationRequest
from util import LoggingLevelRouter


class SquareValidationService(
    ModelValidationService[
        Square
    ]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe Square or SquareBlueprint which can be used directly.

    Attributes:
        concrete_extractor: SquareExtractor
        blueprint_extractor: SquareBlueprintExtractor

    Provides:
        -   def extract_concrete_item(
                    request: SquareValidationRequest
            ) -> ValidationResult[Square]
            
        -   def extract_blueprint(
                    request: SquareValidationRequest
            ) -> ValidationResult[SquareBlueprint]

    Super Class:
        ModelValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: Optional[SquareExtractor] | None = None,
            blueprint_extractor: Optional[SquareBlueprintExtractor] | None = None,
    ):
        """
        Args:
            concrete_extractor: Optional[SquareExtractor]
            blueprint_extractor: Optional[SquareBlueprintExtractor]
        """
        super().__init__(
            concrete_extractor=concrete_extractor or SquareExtractor(),
            blueprint_extractor=blueprint_extractor or SquareBlueprintExtractor(),
        )
        
    @property
    def concrete_extractor(self) -> SquareExtractor:
        return cast(SquareExtractor, super().concrete_extractor)
    
    @property
    def blueprint_extractor(self) -> SquareBlueprintExtractor:
        return cast(SquareBlueprintExtractor, super().blueprint_extractor)

    @LoggingLevelRouter.monitor
    def extract_concrete_item(
            self,
            request: SquareValidationRequest,
    ) -> ValidationResult[Square]:
        """
        Extract a safe Square which a client directly uses.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a product in the success result.
        Args:
            request: SquareValidationRequest
        Result:
            ValidationResult[Square]
        Raises:
            SquareValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.concrete_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                SquareValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareValidationServiceException.MSG,
                    err_code=SquareValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        concrete_item = cast(Square, validation.payload)
        return ValidationResult.success(concrete_item)
        
    @LoggingLevelRouter.monitor
    def extract_blueprint(
            self,
            request: SquareValidationRequest,
    ) -> ValidationResult[SquareBlueprint]:
        """
        Extract a safe SquareBlueprint for a Builder.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a blueprint in the success result.
        Args:
            request: SquareValidationRequest
        Result:
            ValidationResult[SquareBlueprint]
        Raises:
            SquareValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.blueprint_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                SquareValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareValidationServiceException.MSG,
                    err_code=SquareValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        blueprint = cast(SquareBlueprint, validation.payload)
        return ValidationResult.success(blueprint)