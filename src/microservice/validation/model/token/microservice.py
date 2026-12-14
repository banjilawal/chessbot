# src/microservice/validation/model/token/microservice.py

"""
Module: microservice.validation.model.token.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from domain import Token, TokenBlueprint
from err import TokenValidationServiceException
from microservice import ModelValidationService
from production import TokenBlueprintExtractor, TokenExtractor
from request import TokenValidationRequest
from util import LoggingLevelRouter


class TokenValidationService(
    ModelValidationService[
        Token
    ]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe Token or TokenBlueprint which can be used directly.

    Attributes:
        concrete_extractor: TokenExtractor
        blueprint_extractor: TokenBlueprintExtractor

    Provides:
        -   def extract_concrete_item(
                    request: TokenValidationRequest
            ) -> ValidationResult[Token]
            
        -   def extract_blueprint(
                    request: TokenValidationRequest
            ) -> ValidationResult[TokenBlueprint]

    Super Class:
        ModelValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: Optional[TokenExtractor] | None = None,
            blueprint_extractor: Optional[TokenBlueprintExtractor] | None = None,
    ):
        """
        Args:
            concrete_extractor: Optional[TokenExtractor]
            blueprint_extractor: Optional[TokenBlueprintExtractor]
        """
        super().__init__(
            concrete_extractor=concrete_extractor or TokenExtractor(),
            blueprint_extractor=blueprint_extractor or TokenBlueprintExtractor(),
        )
        
    @property
    def concrete_extractor(self) -> TokenExtractor:
        return cast(TokenExtractor, super().concrete_extractor)
    
    @property
    def blueprint_extractor(self) -> TokenBlueprintExtractor:
        return cast(TokenBlueprintExtractor, super().blueprint_extractor)

    @LoggingLevelRouter.monitor
    def extract_concrete_item(
            self,
            request: TokenValidationRequest,
    ) -> ValidationResult[Token]:
        """
        Extract a safe Token which a client directly uses.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a product in the success result.
        Args:
            request: TokenValidationRequest
        Result:
            ValidationResult[Token]
        Raises:
            TokenValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.concrete_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                TokenValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TokenValidationServiceException.MSG,
                    err_code=TokenValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        concrete_item = cast(Token, validation.payload)
        return ValidationResult.success(concrete_item)
        
    @LoggingLevelRouter.monitor
    def extract_blueprint(
            self,
            request: TokenValidationRequest,
    ) -> ValidationResult[TokenBlueprint]:
        """
        Extract a safe TokenBlueprint for a Builder.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a blueprint in the success result.
        Args:
            request: TokenValidationRequest
        Result:
            ValidationResult[TokenBlueprint]
        Raises:
            TokenValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.blueprint_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                TokenValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=TokenValidationServiceException.MSG,
                    err_code=TokenValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        blueprint = cast(TokenBlueprint, validation.payload)
        return ValidationResult.success(blueprint)