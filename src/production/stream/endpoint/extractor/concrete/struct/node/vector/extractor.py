# src/production/stream/endpoint/extractor/concrete/struct/node/vector/extractor.py

"""
Module: production.stream.endpoint.extractor.concrete.struct.node.vector.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import ValidationResult
from domain import VectorNode
from err import VectorNodeNullException
from production import NodeExtractor
from transit import VectorNodeCarrier, VectorNodeValidationDispatcher
from util import LoggingLevelRouter


class VectorNodeExtractor(
    NodeExtractor[
        VectorNode
    ]
):
    """
    Role
        -   Extractor, Unwrapper

    Responsibilities:
        1.  Delivers a safe VectorNode which a client can use directly.

    Attributes:
        dispatcher: VectorNodeValidationDispatcher

    Provides:
        -   def execute(candidate) -> ValidationResult[VectorNode]

    Super Class:
        NodeExtractor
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
    def execute(self, candidate: Any) -> ValidationResult[VectorNode]:
        """
        Deliver a safe VectorNode to use.
        
        Action:
            1.  Send an exception chain in the ValidationResult if either:
                    -   The dispatcher
                    -   The object is null
            2.  Otherwise, send the success result.
        Args:
            candidate: Any
        Result:
            ValidationResult[VectorNode]
        Raises:
            VectorNodeExtractorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Handoff the request for assignment to a worker. ---#
        validation = self.dispatcher.execute(candidate)
        
        # Handle the case where safety is not certified.
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeExtractorException.MSG,
                    err_code=VectorNodeExtractorException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Cast the payload for additional processing. ---#
        carrier = cast(VectorNodeCarrier, validation.payload)
        
        # Handle the case where the carrier does not have a concrete product.
        if not carrier.has_concrete_item:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeExtractorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeExtractorException.MSG,
                    err_code=VectorNodeExtractorException.ERR_CODE,
                    ex=VectorNodeNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNodeNullException.MSG,
                        err_code=VectorNodeNullException.ERR_CODE,
                    )
                )
            )
        # --- Send the work product ---#
        carried_item = cast(VectorNode, carrier.entity)
        return ValidationResult.success(carried_item)