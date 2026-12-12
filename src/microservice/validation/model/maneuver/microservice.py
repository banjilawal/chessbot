# src/microservice/validation/model/maneuver/microservice.py

"""
Module: microservice.validation.model.maneuver.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from domain import Maneuver, ManeuverBlueprint
from err import ManeuverValidationServiceException
from microservice import ModelValidationService
from production import ManeuverBlueprintExtractor, ManeuverExtractor
from request import ManeuverValidationRequest
from util import LoggingLevelRouter


class ManeuverValidationService(
    ModelValidationService[
        Maneuver
    ]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe Maneuver or ManeuverBlueprint which can be used directly.

    Attributes:
        concrete_extractor: ManeuverExtractor
        blueprint_extractor: ManeuverBlueprintExtractor

    Provides:
        -   def extract_concrete_item(
                    request: ManeuverValidationRequest
            ) -> ValidationResult[Maneuver]
            
        -   def extract_blueprint(
                    request: ManeuverValidationRequest
            ) -> ValidationResult[ManeuverBlueprint]

    Super Class:
        ModelValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: Optional[ManeuverExtractor] | None = None,
            blueprint_extractor: Optional[ManeuverBlueprintExtractor] | None = None,
    ):
        """
        Args:
            concrete_extractor: Optional[ManeuverExtractor]
            blueprint_extractor: Optional[ManeuverBlueprintExtractor]
        """
        super().__init__(
            concrete_extractor=concrete_extractor or ManeuverExtractor(),
            blueprint_extractor=blueprint_extractor or ManeuverBlueprintExtractor(),
        )
        
    @property
    def concrete_extractor(self) -> ManeuverExtractor:
        return cast(ManeuverExtractor, super().concrete_extractor)
    
    @property
    def blueprint_extractor(self) -> ManeuverBlueprintExtractor:
        return cast(ManeuverBlueprintExtractor, super().blueprint_extractor)

    @LoggingLevelRouter.monitor
    def extract_concrete_item(
            self,
            request: ManeuverValidationRequest,
    ) -> ValidationResult[Maneuver]:
        """
        Extract a safe Maneuver which a client directly uses.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a product in the success result.
        Args:
            request: ManeuverValidationRequest
        Result:
            ValidationResult[Maneuver]
        Raises:
            ManeuverValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.concrete_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                ManeuverValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ManeuverValidationServiceException.MSG,
                    err_code=ManeuverValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        concrete_item = cast(Maneuver, validation.payload)
        return ValidationResult.success(concrete_item)
        
    @LoggingLevelRouter.monitor
    def extract_blueprint(
            self,
            request: ManeuverValidationRequest,
    ) -> ValidationResult[ManeuverBlueprint]:
        """
        Extract a safe ManeuverBlueprint for a Builder.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a blueprint in the success result.
        Args:
            request: ManeuverValidationRequest
        Result:
            ValidationResult[ManeuverBlueprint]
        Raises:
            ManeuverValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.blueprint_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                ManeuverValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=ManeuverValidationServiceException.MSG,
                    err_code=ManeuverValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        blueprint = cast(ManeuverBlueprint, validation.payload)
        return ValidationResult.success(blueprint)