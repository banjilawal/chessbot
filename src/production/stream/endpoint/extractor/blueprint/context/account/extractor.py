# src/production/stream/endpoint/extractor/blueprint/context/account/extractor.py

"""
Module: production.stream.endpoint.extractor.blueprint.context.account.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from domain import AccountContextBlueprint
from err import AccountContextBlueprintNullException
from production import ContextBlueprintExtractor
from transit import AccountContextCarrier, AccountContextValidationDispatcher
from util import LoggingLevelRouter


class AccountContextBlueprintExtractor(
    ContextBlueprintExtractor[
        AccountContextBlueprint
    ]
):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Deliver a safe AccountContextBlueprint which an AccountContextBuilder can use.

    Attributes:
        dispatcher: AccountContextValidationDispatcher

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[AccountContextBlueprint]

    Super Class:
        ContextBlueprintExtractor
    """
    
    def __init__(
            self,
            dispatcher: Optional[AccountContextValidationDispatcher] | None = None,
    ):
        """
        Args:
            dispatcher: Optional[AccountContextValidationDispatcher]
        """
        super().__init__(
            dispatcher=dispatcher or AccountContextValidationDispatcher()
        )
    
    @property
    def dispatcher(self) -> AccountContextValidationDispatcher:
        return cast(
            AccountContextValidationDispatcher, super().dispatcher
        )
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[AccountContextBlueprint]:
        """
        Deliver a safe AccountContextBlueprint which a ContextBuilder can use.

        Action:
            1.  Send an exception chain in the ValidationResult if either:
                    -   The dispatcher
                    -   The object is null
            2.  Otherwise, send the AccountContextBlueprint object in the success result.
        Args:
            candidate: Any
        Result:
            ValidationResult[AccountContextBlueprint]
        Raises:
            AccountContextBlueprintExtractorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request for assignment to a worker. ---#
        validation = self.dispatcher.execute(candidate)
        
        # Handle the case where safety is not certified.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountContextBlueprintExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountContextBlueprintExtractorException.MSG,
                    err_code=AccountContextBlueprintExtractorException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Cast the validation payload for additional processing. ---#
        carrier = cast(AccountContextCarrier, validation.payload)
        fingerprint = carrier.extract_blueprint()
        
        # Handle the case where the carrier did not produce a ContextBlueprint.
        if not fingerprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountContextBlueprintExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountContextBlueprintExtractorException.MSG,
                    err_code=AccountContextBlueprintExtractorException.ERR_CODE,
                    ex=AccountContextBlueprintNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountContextBlueprintNullException.MSG,
                        err_code=AccountContextBlueprintNullException.ERR_CODE,
                    )
                )
            )
        # --- Else send the work product. ---#
        blueprint = fingerprint
        return ValidationResult.success(blueprint)