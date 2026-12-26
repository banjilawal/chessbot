# src/bootstrap/validation/struct/node/vector/loader.py

"""
Module: bootstrap.validation.struct.node.vector.loader
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, Type, cast

from artifcat import ValidationResult
from assurance import VectorNodeLayerToolkit
from bootstrap import NodeValidationLoader
from domain import VectorNode, VectorNodeTrace
from err import (
    EmptyVectorNodeCarrierException, VectorNodeValidationLoaderException,
    VectorNodeValidationRequestNullException
)
from request import VectorNodeValidationRequest
from transit import VectorNodeCarrier

from util import LoggingLevelRouter


class VectorNodeLoader(NodeValidationLoader[VectorNode]):
    """
    Role
        -   Process Bootstrapper

    Responsibilities:
        1.  Run type and null checks on items requiring VectorNode validation.

    Attributes:
        toolkit: VectorNodeLayerToolkit

    Provides:
        -   def execute(item: Any) -> ValidationResult[VectorNode[T]

    Super Class:
        NodeLoader
    """
    
    def __init__(
            self,
            toolkit: Optional[VectorNodeLayerToolkit] | None = None,
    ):
        """
        Args:
            toolkit: Optional[VectorNodeLayerToolkit]
        """
        super().__init__(toolkit=toolkit or VectorNodeLayerToolkit())
    
    @property
    def toolkit(self) -> VectorNodeLayerToolkit:
        return cast(VectorNodeLayerToolkit, super().toolkit)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult[VectorNodeTrace]:
        """
        Model the VectorNodeBlueprint to validate the candidate.

        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                -   The candidate is null or not a VectorNodeValidatorRequest.
                -   The request payload is either:
                        -   Null
                        -   Not a VectorNodeCarrier
                        -   An empty VectorNodeCarrier.
                -   A blueprint cannot be modeled from the carrier.
            2.  Otherwise, pack the original carrier and the blueprint in a VectorNode
                for the success result.
        Args:
            candidate: Any
        Returns:
            ValidationResult[VectorNodeTrace]
        Raises:
            VectorNodeLoaderException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where the candidate is null or the rong type.
        priming = self.toolkit.priming_validator.execute(
            candidate=candidate,
            target_model=VectorNodeValidationRequest,
            null_exception=VectorNodeValidationRequestNullException(),
        )
        if priming.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeValidationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeValidationLoaderException.MSG,
                    err_code=VectorNodeValidationLoaderException.ERR_CODE,
                    ex=priming.exception,
                )
            )
        # --- Cast priming to request for additional tests. ---#
        request = cast(VectorNodeValidationRequest, priming.payload)
        
        # Handle the case where request.item is the wrong carrier type.
        model_validation = self.toolkit.priming_validator.execute(
            candidate=request.item,
            target_model=self.toolkit.types.carrier,
            null_exception=self.toolkit.nulls.model,
        )
        if model_validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeValidationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeValidationLoaderException.MSG,
                    err_code=VectorNodeValidationLoaderException.ERR_CODE,
                    ex=model_validation.exception,
                )
            )
        # --- Cast model_validation payload to carrier then model blueprint. ---#
        carrier = cast(VectorNodeCarrier, model_validation.payload)
        blueprint = carrier.extract_blueprint()
        
        # Handle the case where the blueprint is null.
        if blueprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeValidationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeValidationLoaderException.MSG,
                    err_code=VectorNodeValidationLoaderException.ERR_CODE,
                    ex=EmptyVectorNodeCarrierException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=EmptyVectorNodeCarrierException.MSG,
                        err_code=EmptyVectorNodeCarrierException.ERR_CODE,
                    )
                )
            )
        # --- SEND_THE_WORK_PRODUCT ---#
        trace = VectorNodeTrace(reference=carrier, blueprint=blueprint)
        return ValidationResult.success(trace)