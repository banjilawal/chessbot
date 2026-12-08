# src/production/endpoint/extractor/concrete/model/account/extractor.py

"""
Module: production.endpoint.extractor.concrete.model.account.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from domain import Account
from err import AccountCarrierEmptyException
from production import ModelExtractor
from transit import AccountCarrier, AccountValidationDispatcher
from util import LoggingLevelRouter


class AccountExtractor(ModelExtractor[Account]):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Delivers an Account which a client can directly use.

    Attributes:
        dispatcher: AccountValidationDispatcher

    Provides:
        -   def execute(self, candidate) -> ValidationResult[Account]

    Super Class:
        ModelExtractor
    """
    
    def __init__(self, dispatcher: Optional[AccountValidationDispatcher] | None = None,):
        super().__init__(dispatcher=dispatcher or AccountValidationDispatcher())
        
    @property
    def dispatcher(self) -> AccountValidationDispatcher:
        return cast(AccountValidationDispatcher, super().dispatcher)

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[Account]:
        """
        Deliver a safe Account instance which can be directly used.
        
        Action:
            1.  Send an exception chain in the ValidationResult if either:
                    -   The dispatcher
                    -   The object is null
            2.  Otherwise, send the Account object in the success result.
        Args:
            candidate: Any
        Result:
            ValidationResult[Account]
        Raises:
            AccountExtractorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request for assignment to a worker. ---#
        validation = self.dispatcher.execute(candidate)
        
        # Handle the case that safety is not certified.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountExtractorException.MSG,
                    err_code=AccountExtractorException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Cast the payload for additional processing. ---#
        carrier = cast(AccountCarrier, validation.payload)
        
        # Handle the case that the carrier does not have a concrete product.
        if not carrier.has_concrete_item:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountExtractorException.MSG,
                    err_code=AccountExtractorException.ERR_CODE,
                    ex=AccountCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountCarrierEmptyException.MSG,
                        err_code=AccountCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        # --- Cast carrier.entity for null testing. ---#
        carried_item = cast(Account, carrier.entity)
        
        # Handle the case that the concrete item is null.
        if carried_item is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountExtractorException.MSG,
                    err_code=AccountExtractorException.ERR_CODE,
                    ex=AccountNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountNullException.MSG,
                        err_code=AccountNullException.ERR_CODE,
                    )
                )
            )
        # --- Send the work product. ---#
        return ValidationResult.success(carried_item)