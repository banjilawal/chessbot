# src/microservice/validation/model/path/microservice.py

"""
Module: microservice.validation.model.path.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from domain import Path, PathBlueprint
from err import PathValidationServiceException
from microservice import ModelValidationService
from production import PathBlueprintExtractor, PathExtractor
from request import PathValidationRequest
from util import LoggingLevelRouter


class PathValidationService(
    ModelValidationService[
        Path
    ]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe Path or PathBlueprint which can be used directly.

    Attributes:
        concrete_extractor: PathExtractor
        blueprint_extractor: PathBlueprintExtractor

    Provides:
        -   def extract_concrete_item(
                    request: PathValidationRequest
            ) -> ValidationResult[Path]
            
        -   def extract_blueprint(
                    request: PathValidationRequest
            ) -> ValidationResult[PathBlueprint]

    Super Class:
        ModelValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: Optional[PathExtractor] | None = None,
            blueprint_extractor: Optional[PathBlueprintExtractor] | None = None,
    ):
        """
        Args:
            concrete_extractor: Optional[PathExtractor]
            blueprint_extractor: Optional[PathBlueprintExtractor]
        """
        super().__init__(
            concrete_extractor=concrete_extractor or PathExtractor(),
            blueprint_extractor=blueprint_extractor or PathBlueprintExtractor(),
        )
        
    @property
    def concrete_extractor(self) -> PathExtractor:
        return cast(PathExtractor, super().concrete_extractor)
    
    @property
    def blueprint_extractor(self) -> PathBlueprintExtractor:
        return cast(PathBlueprintExtractor, super().blueprint_extractor)

    @LoggingLevelRouter.monitor
    def extract_concrete_item(
            self,
            request: PathValidationRequest,
    ) -> ValidationResult[Path]:
        """
        Extract a safe Path which a client directly uses.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a product in the success result.
        Args:
            request: PathValidationRequest
        Result:
            ValidationResult[Path]
        Raises:
            PathValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.concrete_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                PathValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PathValidationServiceException.MSG,
                    err_code=PathValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        concrete_item = cast(Path, validation.payload)
        return ValidationResult.success(concrete_item)
        
    @LoggingLevelRouter.monitor
    def extract_blueprint(
            self,
            request: PathValidationRequest,
    ) -> ValidationResult[PathBlueprint]:
        """
        Extract a safe PathBlueprint for a Builder.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a blueprint in the success result.
        Args:
            request: PathValidationRequest
        Result:
            ValidationResult[PathBlueprint]
        Raises:
            PathValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.blueprint_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                PathValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=PathValidationServiceException.MSG,
                    err_code=PathValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        blueprint = cast(PathBlueprint, validation.payload)
        return ValidationResult.success(blueprint)