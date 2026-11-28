# src/production/endpoint/validation/context/node/vector/y/inspector.py

"""
Module: production.endpoint.validation.context.node.vector.y.inspector
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, cast

from artifcat import ValidationResult
from domain import VectorNodeContext, VectorNodeContextBlueprint, VectorNodeContextPrimeExtract
from err import NumberNullException
from production import VectorNodeContextInspector
from transit import VectorNodeContextCarrier
from util import LoggingLevelRouter

class VectorNodeYContextInspector(VectorNodeContextInspector[int]):
    """
    Role
        - Integrity, Consistency Maintenance

    Responsibilities:
        1.  Ensure a VectorNodeContextCarrier with a x payload is safe to use.
        
    Attributes:
        toolkit: VectorLayerToolkit

    Provides:
        -   def execute(
                    candidate: Any,
                    prime_extract: VectorNodeContextPrimeExtract,
            ) -> ValidationResult[VectorNodeContextCarrier]

    Super Class:
        VectorNodeContextInspector
    """
    def __init__(self):
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(
            self,
            candidate: Any,
            prime_extract: VectorNodeContextPrimeExtract,
    ) -> ValidationResult[VectorNodeContextCarrier]:
        """
        Assure a candidate is a safe Vector-x-Context to use or build.

        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                    -   The prime_extract is faulty.
                    -   The blueprint.x attribute is null
                    -   Either candidate or blueprint.x is flagged.
                    -   THe candidate and blueprint.x do not match.
            2.  Otherwise, encapsulate the requested product in the success result.
        Args:
            candidate: Any
            prime_extract: VectorNodeContextPrimeExtract
        Returns:
            ValidationResult[VectorNodeContextCarrier]
        Raises:
            VectorNodeYContextInspectorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get the PrimeExtract and Blueprint for additional processing. ---#
        fingerprint = prime_extract.reference.extract_blueprint()
        
        # Handle the case that a blueprint cannot be created.
        if fingerprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeYContextInspectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeYContextInspectorException.MSG,
                    err_code=VectorNodeYContextInspectorException.ERR_CODE,
                    ex=VectorNodeContextCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNodeContextCarrierEmptyException.MSG,
                        err_code=VectorNodeContextCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        # Handle the case that the y attribute is not set.
        if fingerprint.y is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeYContextInspectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeYContextInspectorException.MSG,
                    err_code=VectorNodeYContextInspectorException.ERR_CODE,
                    ex=NumberNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=NumberNullException.MSG,
                        err_code=NumberNullException.ERR_CODE,
                    )
                )
            )
        # --- Process corresponding blueprint and candidate attributes. --#
        validation = self.toolkit.number_validator.execute(fingerprint.y)
        if validation.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeYContextInspectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeYContextInspectorException.MSG,
                    err_code=VectorNodeYContextInspectorException.ERR_CODE,
                    ex=validation.exception,
                )
            )
        # --- Extract the validation payload. ---#
        y = cast(int, validation.payload)
        
        # --- Forward the appropriate work product to the caller. ---#
        
        # The client wants a safe VectorNodeContext.
        if prime_extract.recipient_wants_model:
            model = VectorNodeContext(y=y)
            payload = VectorNodeContextCarrier(model=model)
            return ValidationResult.success(payload)
        
        # Otherwise, the client is a VectorNodeContextBuilder that needs a Blueprint.
        blueprint = VectorNodeContextBlueprint(y=y)
        blueprint.mark_as_validated()
        payload = VectorNodeContextCarrier(blueprint=blueprint)
        return ValidationResult.success(payload)
