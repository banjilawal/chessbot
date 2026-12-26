# src/production/stream/endpoint/extractor/blueprint/struct/node/vector/extractor.py

"""
Module: production.stream.endpoint.extractor.blueprint.struct.node.vector.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from domain import VectorNodeBlueprint
from production import NodeBlueprintExtractor
from transit import VectorNodeCarrier, VectorNodeValidationDispatcher
from util import LoggingLevelRouter


class VectorNodeBlueprintExtractor(
    NodeBlueprintExtractor[
        VectorNodeBlueprint
    ]
):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Deliver a safe VectorNodeBlueprint which a VectorNodeBuilder can use.

    Attributes:
        dispatcher: VectorNodeValidationDispatcher

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[VectorNodeBlueprint]

    Super Class:
        NodeBlueprintExtractor
    """
    
    def __init__(
            self, 
            dispatcher: Optional[VectorNodeValidationDispatcher] | None = None,
    ):
        """
        Args:
            dispatcher: Optional[VectorNodeValidationDispatcher]
        """
        super().__init__(
            dispatcher=dispatcher or VectorNodeValidationDispatcher()
        )
        
    @property
    def dispatcher(self) -> VectorNodeValidationDispatcher:
        return cast(
            VectorNodeValidationDispatcher, super().dispatcher
        )

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[VectorNodeBlueprint]:
        """
        Deliver a safe VectorNodeBlueprint which a Builder can use.
        
        Action:
            1.  Send an exception chain in the ValidationResult if either:
                    -   The dispatcher
                    -   The object is null
            2.  Otherwise, send the VectorNodeBlueprint object in the success result.
        Args:
            candidate: Any
        Result:
            ValidationResult[VectorNodeBlueprint]
        Raises:
            VectorNodeBlueprintExtractorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request for assignment to a worker. ---#
        validation = self.dispatcher.execute(candidate)
        
        # Handle the case where safety is not certified.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeBlueprintExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeBlueprintExtractorException.MSG,
                    err_code=VectorNodeBlueprintExtractorException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Cast the validation payload for additional processing. ---#
        carrier = cast(VectorNodeCarrier, validation.payload)
        fingerprint = carrier.extract_blueprint()
        
        # Handle the case where the carrier did not produce a blueprint.
        if not fingerprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeBlueprintExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeBlueprintExtractorException.MSG,
                    err_code=VectorNodeBlueprintExtractorException.ERR_CODE,
                    ex=VectorNodeBlueprintNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNodeBlueprintNullException.MSG,
                        err_code=VectorNodeBlueprintNullException.ERR_CODE,
                    )
                )
            )
        # --- Else send the work product. ---#
        blueprint = fingerprint
        return ValidationResult.success(blueprint)