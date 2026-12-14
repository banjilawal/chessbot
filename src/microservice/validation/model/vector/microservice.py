# src/microservice/validation/model/vector/microservice.py

"""
Module: microservice.validation.model.vector.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from domain import Vector, VectorBlueprint
from err import VectorValidationServiceException
from microservice import ModelValidationService
from production import VectorBlueprintExtractor, VectorExtractor
from request import VectorValidationRequest
from util import LoggingLevelRouter


class VectorValidationService(
    ModelValidationService[
        Vector
    ]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe Vector or VectorBlueprint which can be used directly.

    Attributes:
        concrete_extractor: VectorExtractor
        blueprint_extractor: VectorBlueprintExtractor

    Provides:
        -   def extract_concrete_item(
                    request: VectorValidationRequest
            ) -> ValidationResult[Vector]
            
        -   def extract_blueprint(
                    request: VectorValidationRequest
            ) -> ValidationResult[VectorBlueprint]

    Super Class:
        ModelValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: Optional[VectorExtractor] | None = None,
            blueprint_extractor: Optional[VectorBlueprintExtractor] | None = None,
    ):
        """
        Args:
            concrete_extractor: Optional[VectorExtractor]
            blueprint_extractor: Optional[VectorBlueprintExtractor]
        """
        super().__init__(
            concrete_extractor=concrete_extractor or VectorExtractor(),
            blueprint_extractor=blueprint_extractor or VectorBlueprintExtractor(),
        )
        
    @property
    def concrete_extractor(self) -> VectorExtractor:
        return cast(VectorExtractor, super().concrete_extractor)
    
    @property
    def blueprint_extractor(self) -> VectorBlueprintExtractor:
        return cast(VectorBlueprintExtractor, super().blueprint_extractor)

    @LoggingLevelRouter.monitor
    def extract_concrete_item(
            self,
            request: VectorValidationRequest,
    ) -> ValidationResult[Vector]:
        """
        Extract a safe Vector which a client directly uses.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a product in the success result.
        Args:
            request: VectorValidationRequest
        Result:
            ValidationResult[Vector]
        Raises:
            VectorValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.concrete_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorValidationServiceException.MSG,
                    err_code=VectorValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        concrete_item = cast(Vector, validation.payload)
        return ValidationResult.success(concrete_item)
        
    @LoggingLevelRouter.monitor
    def extract_blueprint(
            self,
            request: VectorValidationRequest,
    ) -> ValidationResult[VectorBlueprint]:
        """
        Extract a safe VectorBlueprint for a Builder.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a blueprint in the success result.
        Args:
            request: VectorValidationRequest
        Result:
            ValidationResult[VectorBlueprint]
        Raises:
            VectorValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.blueprint_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorValidationServiceException.MSG,
                    err_code=VectorValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        blueprint = cast(VectorBlueprint, validation.payload)
        return ValidationResult.success(blueprint)