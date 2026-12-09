# src/microservice/validation/struct/node/vector/microservice.py

"""
Module: microservice.validation.struct.node.vector.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from domain import VectorNode, VectorNodeBlueprint
from err import VectorNodeValidationServiceException
from microservice import NodeValidationService
from production import VectorNodeBlueprintExtractor, VectorNodeExtractor
from request import VectorNodeValidationRequest
from util import LoggingLevelRouter


class VectorNodeValidationService(
    NodeValidationService[
        VectorNode
    ]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe VectorNode or VectorNodeBlueprint which can be used directly.

    Attributes:
        concrete_extractor: VectorNodeExtractor
        blueprint_extractor: VectorNodeBlueprintExtractor

    Provides:
        -   def extract_concrete_item(
                    request: VectorNodeValidationRequest
            ) -> ValidationResult[VectorNode]
            
        -   def extract_blueprint(
                    request: VectorNodeValidationRequest
            ) -> ValidationResult[VectorNodeBlueprint]

    Super Class:
        NodeValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: Optional[VectorNodeExtractor] | None = None,
            blueprint_extractor: Optional[VectorNodeBlueprintExtractor] | None = None,
    ):
        """
        Args:
            concrete_extractor: Optional[VectorNodeExtractor]
            blueprint_extractor: Optional[VectorNodeBlueprintExtractor]
        """
        super().__init__(
            concrete_extractor=concrete_extractor or VectorNodeExtractor(),
            blueprint_extractor=blueprint_extractor or VectorNodeBlueprintExtractor(),
        )
        
    @property
    def concrete_extractor(self) -> VectorNodeExtractor:
        return cast(VectorNodeExtractor, super().concrete_extractor)
    
    @property
    def blueprint_extractor(self) -> VectorNodeBlueprintExtractor:
        return cast(VectorNodeBlueprintExtractor, super().blueprint_extractor)

    @LoggingLevelRouter.monitor
    def extract_concrete_item(
            self,
            request: VectorNodeValidationRequest,
    ) -> ValidationResult[VectorNode]:
        """
        Extract a safe VectorNode which a client directly uses.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a product in the success result.
        Args:
            request: VectorNodeValidationRequest
        Result:
            ValidationResult[VectorNode]
        Raises:
            VectorNodeValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the NodeExtractor. ---#
        validation = self.concrete_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeValidationServiceException.MSG,
                    err_code=VectorNodeValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        concrete_item = cast(VectorNode, validation.payload)
        return ValidationResult.success(concrete_item)
        
    @LoggingLevelRouter.monitor
    def extract_blueprint(
            self,
            request: VectorNodeValidationRequest,
    ) -> ValidationResult[VectorNodeBlueprint]:
        """
        Extract a safe VectorNodeBlueprint for a Builder.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a blueprint in the success result.
        Args:
            request: VectorNodeValidationRequest
        Result:
            ValidationResult[VectorNodeBlueprint]
        Raises:
            VectorNodeValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_blueprint"
        
        # --- Handoff the request to the NodeExtractor. ---#
        validation = self.blueprint_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeValidationServiceException.MSG,
                    err_code=VectorNodeValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        blueprint = cast(VectorNodeBlueprint, validation.payload)
        return ValidationResult.success(blueprint)