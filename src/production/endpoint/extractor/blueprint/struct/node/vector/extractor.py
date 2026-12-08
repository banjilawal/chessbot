# src/production/endpoint/extractor/blueprint/struct/node/vector/extractor.py

"""
Module: production.endpoint.extractor.blueprint.struct.node.vector.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from domain import VectorNode
from err import VectorNodeNullException
from production import NodeBlueprintExtractor
from transit import VectorNodeCarrier, VectorNodeValidationDispatcher
from util import LoggingLevelRouter


class VectorNodeBlueprintExtractor(
    NodeBlueprintExtractor[
        VectorNode
    ]
):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Delivers an VectorNode which a client can directly use.

    Attributes:
        dispatcher: VectorNodeValidationDispatcher

    Provides:
        -   def execute(self, candidate) -> ValidationResult[VectorNode]

    Super Class:
        NodeBlueprintExtractor
    """
    
    def __init__(
            self, 
            dispatcher: Optional[VectorNodeValidationDispatcher] | None = None,
    ):
        super().__init__(dispatcher=dispatcher or VectorNodeValidationDispatcher())
        
    @property
    def dispatcher(self) -> VectorNodeValidationDispatcher:
        return super().dispatcher

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[VectorNode]:
        """
        Deliver a safe VectorNode instance which can be directly used.
        
        Action:
            1.  Send an exception chain in the ValidationResult if either:
                    -   The dispatcher
                    -   The object is null
            2.  Otherwise, send the VectorNode object in the success result.
        Args:
            candidate: Any
        Result:
            ValidationResult[VectorNode]
        Raises:
            VectorNodeBlueprintExtractorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request for assignment to a worker. ---#
        validation = self.dispatcher.execute(candidate)
        
        # Handle the case that safety is not certified.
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
        # --- Cast the payload for additional processing. ---#
        carrier = cast(VectorNodeCarrier, validation.payload)
        
        # Handle the case that the carrier does not have a blueprint product.
        if not carrier.has_blueprint:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeBlueprintExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeBlueprintExtractorException.MSG,
                    err_code=VectorNodeBlueprintExtractorException.ERR_CODE,
                    ex=VectorNodeCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNodeCarrierEmptyException.MSG,
                        err_code=VectorNodeCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        # --- Cast carrier.entity for null testing. ---#
        blueprint = carrier.extract_blueprint()
        
        # Handle the case that the blueprint item is null.
        if blueprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeBlueprintExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeBlueprintExtractorException.MSG,
                    err_code=VectorNodeBlueprintExtractorException.ERR_CODE,
                    ex=VectorNodeNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNodeNullException.MSG,
                        err_code=VectorNodeNullException.ERR_CODE,
                    )
                )
            )
        # --- Send the work product. ---#
        return ValidationResult.success(blueprint)