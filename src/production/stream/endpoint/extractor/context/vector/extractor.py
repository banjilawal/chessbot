# src/production/stream/endpoint/extractor/context/vector/extractor.py

"""
Module: production.stream.endpoint.extractor.context.vector.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from domain import VectorContext
from err import VectorContextNullException
from production import ContextExtractor
from transit import VectorContextCarrier, VectorContextValidationDispatcher
from util import LoggingLevelRouter


class VectorContextExtractor(
    ContextExtractor[
        VectorContext
    ]
):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Deliver a safe VectorContext which an VectorBuilder can use.

    Attributes:
        dispatcher: VectorContextValidationDispatcher

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[VectorContext]

    Super Class:
        ContextExtractor
    """
    
    def __init__(
            self,
            dispatcher: Optional[VectorContextValidationDispatcher] | None = None,
    ):
        """
        Args:
            dispatcher: Optional[VectorContextValidationDispatcher]
        """
        super().__init__(
            dispatcher=dispatcher or VectorContextValidationDispatcher()
        )
    
    @property
    def dispatcher(self) -> VectorContextValidationDispatcher:
        return cast(
            VectorContextValidationDispatcher, super().dispatcher
        )
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[VectorContext]:
        """
        Deliver a safe VectorContext which a Builder can use.

        Action:
            1.  Send an exception chain in the ValidationResult if either:
                    -   The dispatcher
                    -   The object is null
            2.  Otherwise, send the VectorContext object in the success result.
        Args:
            candidate: Any
        Result:
            ValidationResult[VectorContext]
        Raises:
            VectorContextExtractorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request for assignment to a worker. ---#
        validation = self.dispatcher.execute(candidate)
        
        # Handle the case where safety is not certified.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorContextExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorContextExtractorException.MSG,
                    err_code=VectorContextExtractorException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Cast the validation payload for additional processing. ---#
        carrier = cast(VectorContextCarrier, validation.payload)
        
        # handle the case where The carrier does not have a concrete product.
        if not carrier.has_concrete_item:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorContextExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorContextExtractorException.MSG,
                    err_code=VectorContextExtractorException.ERR_CODE,
                    ex=VectorContextNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorContextNullException.MSG,
                        err_code=VectorContextNullException.ERR_CODE,
                    )
                )
            )
        # --- Send the work product ---#
        carried_item = cast(VectorContext, carrier.entity)
        return ValidationResult.success(carried_item)