# src/microservice/validation/model/account/microservice.py

"""
Module: microservice.validation.model.account.microservice
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import ValidationResult
from domain import Account, AccountBlueprint
from err import AccountValidationServiceException
from microservice import ModelValidationService
from production import AccountBlueprintExtractor, AccountExtractor
from request import AccountValidationRequest
from util import LoggingLevelRouter


class AccountValidationService(
    ModelValidationService[AccountValidationRequest]
):
    """
    Role
        -   Service

    Responsibilities:
        1.  Deliver either a safe Account or AccountBlueprint which can be used directly.

    Attributes:
        concrete_extractor: AccountExtractor
        blueprint_extractor: AccountBlueprintExtractor

    Provides:
        -   def extract_concrete_item(
                    request: AccountValidationRequest
            ) -> ValidationResult[Account]
            
        -   def extract_blueprint(
                    request: AccountValidationRequest
            ) -> ValidationResult[AccountBlueprint]

    Super Class:
        ModelValidationService
    """
    
    def __init__(
            self,
            concrete_extractor: Optional[AccountExtractor] | None = None,
            blueprint_extractor: Optional[AccountBlueprintExtractor] | None = None,
    ):
        """
        Args:
            concrete_extractor: Optional[AccountExtractor]
            blueprint_extractor: Optional[AccountBlueprintExtractor]
        """
        super().__init__(
            concrete_extractor=concrete_extractor or AccountExtractor(),
            blueprint_extractor=blueprint_extractor or AccountBlueprintExtractor(),
        )
        
    @property
    def concrete_extractor(self) -> AccountExtractor:
        return cast(AccountExtractor, super().concrete_extractor)
    
    @property
    def blueprint_extractor(self) -> AccountBlueprintExtractor:
        return cast(AccountBlueprintExtractor, super().blueprint_extractor)

    @LoggingLevelRouter.monitor
    def extract_concrete_item(
            self,
            request: AccountValidationRequest,
    ) -> ValidationResult[Account]:
        """
        Extract an Account which can be used safely.

        Action:
            1.  Send an exception chain if AccountExtractor fails,
            2.  Otherwise, send an Account in the success result.
        Args:
            request: AccountValidationRequest
        Result:
            ValidationResult[Account]
        Raises:
            AccountValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.concrete_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountValidationServiceException.MSG,
                    err_code=AccountValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        concrete_item = cast(Account, validation.payload)
        return ValidationResult.success(concrete_item)
        
    @LoggingLevelRouter.monitor
    def extract_blueprint(
            self,
            request: AccountValidationRequest,
    ) -> ValidationResult[AccountBlueprint]:
        """
        Extract a safe AccountBlueprint which for AccountBuilder.

        Action:
            1.  Send an exception chain if AccountBlueprintExtractor fails,
            2.  Otherwise, send an AccountBlueprint in the success result.
        Args:
            request: AccountValidationRequest
        Result:
            ValidationResult[AccountBlueprint]
        Raises:
            AccountValidationServiceException
        """
        method = f"{self.__class__.__name__}.extract_concrete_item"
        
        # --- Handoff the request to the extractor. ---#
        validation = self.blueprint_extractor.execute(request)
        
        # Handle the case that the request is not fulfilled.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountValidationServiceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountValidationServiceException.MSG,
                    err_code=AccountValidationServiceException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Send the work product. ---#
        blueprint = cast(AccountBlueprint, validation.payload)
        return ValidationResult.success(blueprint)