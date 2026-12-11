# src/microservice/validation/model/rank/microservice.py

"""
Module: microservice.validation.model.rank.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from domain import Rank, RankBlueprint
from err import RankValidationServiceException
from microservice import ModelValidationService
from production import RankBlueprintExtractor, RankExtractor
from request import RankValidationRequest
from util import LoggingLevelRouter


class RankValidationService(
    ModelValidationService[
        Rank
    ]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe Rank or RankBlueprint which can be used directly.

    Attributes:
        concrete_extractor: RankExtractor
        blueprint_extractor: RankBlueprintExtractor

    Provides:
        -   def extract_concrete_item(
                    request: RankValidationRequest
            ) -> ValidationResult[Rank]
            
        -   def extract_blueprint(
                    request: RankValidationRequest
            ) -> ValidationResult[RankBlueprint]

    Super Class:
        ModelValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: Optional[RankExtractor] | None = None,
            blueprint_extractor: Optional[RankBlueprintExtractor] | None = None,
    ):
        """
        Args:
            concrete_extractor: Optional[RankExtractor]
            blueprint_extractor: Optional[RankBlueprintExtractor]
        """
        super().__init__(
            concrete_extractor=concrete_extractor or RankExtractor(),
            blueprint_extractor=blueprint_extractor or RankBlueprintExtractor(),
        )
        
    @property
    def concrete_extractor(self) -> RankExtractor:
        return cast(RankExtractor, super().concrete_extractor)
    
    @property
    def blueprint_extractor(self) -> RankBlueprintExtractor:
        return cast(RankBlueprintExtractor, super().blueprint_extractor)

    @LoggingLevelRouter.monitor
    def extract_concrete_item(
            self,
            request: RankValidationRequest,
    ) -> ValidationResult[Rank]:
        """
        Extract a safe Rank which a client directly uses.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a product in the success result.
        Args:
            request: RankValidationRequest
        Result:
            ValidationResult[Rank]
        Raises:
            RankValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.concrete_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                RankValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=RankValidationServiceException.MSG,
                    err_code=RankValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        concrete_item = cast(Rank, validation.payload)
        return ValidationResult.success(concrete_item)
        
    @LoggingLevelRouter.monitor
    def extract_blueprint(
            self,
            request: RankValidationRequest,
    ) -> ValidationResult[RankBlueprint]:
        """
        Extract a safe RankBlueprint for a Builder.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a blueprint in the success result.
        Args:
            request: RankValidationRequest
        Result:
            ValidationResult[RankBlueprint]
        Raises:
            RankValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.blueprint_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                RankValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=RankValidationServiceException.MSG,
                    err_code=RankValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        blueprint = cast(RankBlueprint, validation.payload)
        return ValidationResult.success(blueprint)