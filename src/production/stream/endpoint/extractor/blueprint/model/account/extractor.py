# src/production/stream/endpoint/extractor/blueprint/model/account/extractor.py

"""
Module: production.stream.endpoint.extractor.blueprint.model.account.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from domain import AccountBlueprint
from err import AccountBlueprintNullException
from production import ModelBlueprintExtractor
from transit import AccountCarrier, AccountValidationDispatcher
from util import LoggingLevelRouter


class AccountBlueprintExtractor(
    ModelBlueprintExtractor[
        AccountBlueprint
    ]
):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Deliver a safe AccountBlueprint which an AccountBuilder can use.

    Attributes:
        dispatcher: AccountValidationDispatcher

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[AccountBlueprint]

    Super Class:
        ModelBlueprintExtractor
    """
    
    def __init__(
            self,
            dispatcher: Optional[AccountValidationDispatcher] | None = None,
    ):
        """
        Args:
            dispatcher: Optional[AccountValidationDispatcher]
        """
        super().__init__(
            dispatcher=dispatcher or AccountValidationDispatcher()
        )
    
    @property
    def dispatcher(self) -> AccountValidationDispatcher:
        return cast(
            AccountValidationDispatcher, super().dispatcher
        )
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[AccountBlueprint]:
        """
        Deliver a safe AccountBlueprint which a Builder can use.

        Action:
            1.  Send an exception chain in the ValidationResult if either:
                    -   The dispatcher
                    -   The object is null
            2.  Otherwise, send the AccountBlueprint object in the success result.
        Args:
            candidate: Any
        Result:
            ValidationResult[AccountBlueprint]
        Raises:
            AccountBlueprintExtractorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request for assignment to a worker. ---#
        validation = self.dispatcher.execute(candidate)
        
        # Handle the case where safety is not certified.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountBlueprintExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountBlueprintExtractorException.MSG,
                    err_code=AccountBlueprintExtractorException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Cast the validation payload for additional processing. ---#
        carrier = cast(AccountCarrier, validation.payload)
        fingerprint = carrier.extract_blueprint()
        
        # Handle the case where the carrier did not produce a blueprint.
        if not fingerprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountBlueprintExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountBlueprintExtractorException.MSG,
                    err_code=AccountBlueprintExtractorException.ERR_CODE,
                    ex=AccountBlueprintNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountBlueprintNullException.MSG,
                        err_code=AccountBlueprintNullException.ERR_CODE,
                    )
                )
            )
        # --- Else send the work product. ---#
        blueprint = fingerprint
        return ValidationResult.success(blueprint)