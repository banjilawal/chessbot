# src/production/stream/endpoint/extractor/blueprint/model/vector/extractor.py

"""
Module: production.stream.endpoint.extractor.blueprint.model.vector.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from domain import VectorBlueprint
from err import VectorBlueprintNullException
from production import ModelBlueprintExtractor
from transit import VectorCarrier, VectorValidationDispatcher
from util import LoggingLevelRouter


class VectorBlueprintExtractor(
    ModelBlueprintExtractor[
        VectorBlueprint
    ]
):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Deliver a safe VectorBlueprint which an VectorBuilder can use.

    Attributes:
        dispatcher: VectorValidationDispatcher

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[VectorBlueprint]

    Super Class:
        ModelBlueprintExtractor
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
    def execute(self, candidate: Any) -> ValidationResult[VectorBlueprint]:
        """
        Deliver a safe VectorBlueprint which a Builder can use.

        Action:
            1.  Send an exception chain in the ValidationResult if either:
                    -   The dispatcher
                    -   The object is null
            2.  Otherwise, send the VectorBlueprint object in the success result.
        Args:
            candidate: Any
        Result:
            ValidationResult[VectorBlueprint]
        Raises:
            VectorBlueprintExtractorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request for assignment to a worker. ---#
        validation = self.dispatcher.execute(candidate)
        
        # Handle the case where safety is not certified.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorBlueprintExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorBlueprintExtractorException.MSG,
                    err_code=VectorBlueprintExtractorException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Cast the validation payload for additional processing. ---#
        carrier = cast(VectorCarrier, validation.payload)
        fingerprint = carrier.extract_blueprint()
        
        # Handle the case where the carrier did not produce a blueprint.
        if not fingerprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorBlueprintExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorBlueprintExtractorException.MSG,
                    err_code=VectorBlueprintExtractorException.ERR_CODE,
                    ex=VectorBlueprintNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorBlueprintNullException.MSG,
                        err_code=VectorBlueprintNullException.ERR_CODE,
                    )
                )
            )
        # --- Else send the work product. ---#
        blueprint = fingerprint
        return ValidationResult.success(blueprint)