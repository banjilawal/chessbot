# src/production/stream/endpoint/extractor/concrete/model/vector/extractor.py

"""
Module: production.stream.endpoint.extractor.concrete.model.vector.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from domain import Vector
from err import VectorNullException
from production import ModelExtractor
from transit import VectorCarrier, VectorValidationDispatcher
from util import LoggingLevelRouter


class VectorExtractor(
    ModelExtractor[
        Vector
    ]
):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Delivers a safe Vector which a client can use directly.

    Attributes:
        dispatcher: VectorValidationDispatcher

    Provides:
        -   def execute(candidate) -> ValidationResult[Vector]

    Super Class:
        ModelExtractor
    """
    
    def __init__(
            self,
            dispatcher: Optional[VectorValidationDispatcher] | None = None,
    ):
        """
        Args:
            dispatcher: Optional[VectorValidationDispatcher]
        """
        super().__init__(
            dispatcher=dispatcher or VectorValidationDispatcher()
        )
    
    @property
    def dispatcher(self) -> VectorValidationDispatcher:
        return cast(
            VectorValidationDispatcher, super().dispatcher
        )
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[Vector]:
        """
        Deliver a safe Vector to use.

        Action:
            1.  Send an exception chain in the ValidationResult if either:
                    -   The dispatcher
                    -   The object is null
            2.  Otherwise, send the success result.
        Args:
            candidate: Any
        Result:
            ValidationResult[Vector]
        Raises:
            VectorExtractorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request for assignment to a worker. ---#
        validation = self.dispatcher.execute(candidate)
        
        # Handle the case where safety is not certified.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorExtractorException.MSG,
                    err_code=VectorExtractorException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Cast the payload for additional processing. ---#
        carrier = cast(VectorCarrier, validation.payload)
        
        # Handle the case where the carrier does not have a concrete product.
        if not carrier.has_concrete_item:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorExtractorException.MSG,
                    err_code=VectorExtractorException.ERR_CODE,
                    ex=VectorNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNullException.MSG,
                        err_code=VectorNullException.ERR_CODE,
                    )
                )
            )
        # --- Send the work product ---#
        carried_item = cast(Vector, carrier.entity)
        return ValidationResult.success(carried_item)