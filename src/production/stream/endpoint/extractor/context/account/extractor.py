# src/production/stream/endpoint/extractor/context/account/extractor.py

"""
Module: production.stream.endpoint.extractor.context.account.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from domain import AccountContext
from err import AccountContextNullException
from production import ContextExtractor
from transit import AccountContextCarrier, AccountContextValidationDispatcher
from util import LoggingLevelRouter


class AccountContextExtractor(
    ContextExtractor[
        AccountContext
    ]
):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Deliver a safe AccountContext which an AccountBuilder can use.

    Attributes:
        dispatcher: AccountContextValidationDispatcher

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[AccountContext]

    Super Class:
        ContextExtractor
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
    def execute(self, candidate: Any) -> ValidationResult[AccountContext]:
        """
        Deliver a safe AccountContext which a Builder can use.

        Action:
            1.  Send an exception chain in the ValidationResult if either:
                    -   The dispatcher
                    -   The object is null
            2.  Otherwise, send the AccountContext object in the success result.
        Args:
            candidate: Any
        Result:
            ValidationResult[AccountContext]
        Raises:
            AccountContextExtractorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request for assignment to a worker. ---#
        validation = self.dispatcher.execute(candidate)
        
        # Handle the case where safety is not certified.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountContextExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountContextExtractorException.MSG,
                    err_code=AccountContextExtractorException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Cast the validation payload for additional processing. ---#
        carrier = cast(AccountContextCarrier, validation.payload)
        
        # handle the case where The carrier does not have a concrete product.
        if not carrier.has_concrete_item:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                AccountContextExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountContextExtractorException.MSG,
                    err_code=AccountContextExtractorException.ERR_CODE,
                    ex=AccountContextNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountContextNullException.MSG,
                        err_code=AccountContextNullException.ERR_CODE,
                    )
                )
            )
        # --- Send the work product ---#
        carried_item = cast(AccountContext, carrier.entity)
        return ValidationResult.success(carried_item)