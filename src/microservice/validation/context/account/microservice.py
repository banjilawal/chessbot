# src/microservice/validation/context/account/microservice.py

"""
Module: microservice.validation.context.account.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from domain import AccountContext, AccountContextBlueprint
from err import AccountContextValidationServiceException
from microservice import ContextValidationService
from production import AccountContextBlueprintExtractor, AccountContextExtractor
from request import AccountContextValidationRequest
from util import LoggingLevelRouter


class AccountContextValidationService(
    ContextValidationService[
        AccountContext
    ]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe AccountContext or AccountContextBlueprint which can be used directly.

    Attributes:
        concrete_extractor: AccountContextExtractor
        blueprint_extractor: AccountContextBlueprintExtractor

    Provides:
        -   def extract_concrete_item(
                    request: AccountContextValidationRequest
            ) -> ValidationResult[AccountContext]
            
        -   def extract_blueprint(
                    request: AccountContextValidationRequest
            ) -> ValidationResult[AccountContextBlueprint]

    Super Class:
        ContextValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: Optional[AccountContextExtractor] | None = None,
            blueprint_extractor: Optional[AccountContextBlueprintExtractor] | None = None,
    ):
        """
        Args:
            concrete_extractor: Optional[AccountContextExtractor]
            blueprint_extractor: Optional[AccountContextBlueprintExtractor]
        """
        super().__init__(
            concrete_extractor=concrete_extractor or AccountContextExtractor(),
            blueprint_extractor=blueprint_extractor or AccountContextBlueprintExtractor(),
        )
        
    @property
    def concrete_extractor(self) -> AccountContextExtractor:
        return cast(AccountContextExtractor, super().concrete_extractor)
    
    @property
    def blueprint_extractor(self) -> AccountContextBlueprintExtractor:
        return cast(AccountContextBlueprintExtractor, super().blueprint_extractor)

    @LoggingLevelRouter.monitor
    def extract_concrete_item(
            self,
            request: AccountContextValidationRequest,
    ) -> ValidationResult[AccountContext]:
        """
        Extract a safe AccountContext which a client directly uses.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a product in the success result.
        Args:
            request: AccountContextValidationRequest
        Result:
            ValidationResult[AccountContext]
        Raises:
            AccountContextValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the ContextExtractor. ---#
        validation = self.concrete_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountContextValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountContextValidationServiceException.MSG,
                    err_code=AccountContextValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        concrete_item = cast(AccountContext, validation.payload)
        return ValidationResult.success(concrete_item)
        
    @LoggingLevelRouter.monitor
    def extract_blueprint(
            self,
            request: AccountContextValidationRequest,
    ) -> ValidationResult[AccountContextBlueprint]:
        """
        Extract a safe AccountContextBlueprint for a Builder.

        Action:
            1.  Send an exception chain if the extractor fails,
            2.  Otherwise, send a blueprint in the success result.
        Args:
            request: AccountContextValidationRequest
        Result:
            ValidationResult[AccountContextBlueprint]
        Raises:
            AccountContextValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_blueprint"
        
        # --- Handoff the request to the ContextExtractor. ---#
        validation = self.blueprint_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountContextValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountContextValidationServiceException.MSG,
                    err_code=AccountContextValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        blueprint = cast(AccountContextBlueprint, validation.payload)
        return ValidationResult.success(blueprint)