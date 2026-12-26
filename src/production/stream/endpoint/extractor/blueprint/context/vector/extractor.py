# src/production/stream/endpoint/extractor/blueprint/context/vector/extractor.py

"""
Module: production.stream.endpoint.extractor.blueprint.context.vector.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from domain import VectorContextBlueprint
from err import VectorContextBlueprintNullException
from production import ContextBlueprintExtractor
from transit import VectorContextCarrier, VectorContextValidationDispatcher
from util import LoggingLevelRouter


class VectorContextBlueprintExtractor(
    ContextBlueprintExtractor[
        VectorContextBlueprint
    ]
):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Deliver a safe VectorContextBlueprint which an VectorContextBuilder can use.

    Attributes:
        dispatcher: VectorContextValidationDispatcher

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[VectorContextBlueprint]

    Super Class:
        ContextBlueprintExtractor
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
    def execute(self, candidate: Any) -> ValidationResult[VectorContextBlueprint]:
        """
        Deliver a safe VectorContextBlueprint which a ContextBuilder can use.

        Action:
            1.  Send an exception chain in the ValidationResult if either:
                    -   The dispatcher
                    -   The object is null
            2.  Otherwise, send the VectorContextBlueprint object in the success result.
        Args:
            candidate: Any
        Result:
            ValidationResult[VectorContextBlueprint]
        Raises:
            VectorContextBlueprintExtractorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request for assignment to a worker. ---#
        validation = self.dispatcher.execute(candidate)
        
        # Handle the case where safety is not certified.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorContextBlueprintExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorContextBlueprintExtractorException.MSG,
                    err_code=VectorContextBlueprintExtractorException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Cast the validation payload for additional processing. ---#
        carrier = cast(VectorContextCarrier, validation.payload)
        fingerprint = carrier.extract_blueprint()
        
        # Handle the case where the carrier did not produce a ContextBlueprint.
        if not fingerprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorContextBlueprintExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorContextBlueprintExtractorException.MSG,
                    err_code=VectorContextBlueprintExtractorException.ERR_CODE,
                    ex=VectorContextBlueprintNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorContextBlueprintNullException.MSG,
                        err_code=VectorContextBlueprintNullException.ERR_CODE,
                    )
                )
            )
        # --- Else send the work product. ---#
        blueprint = fingerprint
        return ValidationResult.success(blueprint)