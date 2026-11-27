# src/production/endpoint/validation/context/node/vector/firstname/inspector.py

"""
Module: production.endpoint.validation.context.node.vector.firstname.inspector
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, List, cast

from artifcat import ValidationResult
from domain import VectorContext, VectorContextBlueprint, VectorContextPrimeExtract
from err import NameNullException
from production import VectorNodeContextInspector
from transit import VectorContextCarrier
from util import LoggingLevelRouter

class VectorFirstnameNodeContextInspector(VectorNodeContextInspector[str]):
    """
    Role
        - Integrity, Consistency Maintenance

    Responsibilities:
        1.  Ensure an VectorContextCarrier with a firstname payload is safe to use.
        
    Attributes:
        toolkit: VectorLayerToolkit

    Provides:
        -   def execute(
                    candidate: Any,
                    prime_extract: VectorContextPrimeExtract,
            ) -> ValidationResult[VectorContextCarrier]

    Super Class:
        VectorContextInspector
    """
    def __init__(self):
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(
            self,
            candidate: Any,
            prime_extract: VectorContextPrimeExtract,
    ) -> ValidationResult[VectorContextCarrier]:
        """
        Assure a candidate is a safe Vector-firstname-Context to use or build.

        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                    -   The prime_extract is faulty.
                    -   The blueprint.firstname attribute is null
                    -   Either candidate or blueprint.firstname is flagged.
                    -   THe candidate and blueprint.firstname do not match.
            2.  Otherwise, encapsulate the requested product in the success result.
        Args:
            candidate: Any
            prime_extract: VectorContextPrimeExtract
        Returns:
            ValidationResult[VectorContextCarrier]
        Raises:
            VectorFirstnameContextInspectorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get the PrimeExtract and Blueprint for additional processing. ---#
        fingerprint = prime_extract.reference.extract_blueprint()
        
        # Handle the case that a blueprint cannot be created.
        if fingerprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorFirstnameContextInspectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorFirstnameContextInspectorException.MSG,
                    err_code=VectorFirstnameContextInspectorException.ERR_CODE,
                    ex=VectorContextCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorContextCarrierEmptyException.MSG,
                        err_code=VectorContextCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        # Handle the case that the firstname attribute is not set.
        if fingerprint.firstname is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorFirstnameContextInspectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorFirstnameContextInspectorException.MSG,
                    err_code=VectorFirstnameContextInspectorException.ERR_CODE,
                    ex=NameNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=NameNullException.MSG,
                        err_code=NameNullException.ERR_CODE,
                    )
                )
            )
        # --- Process corresponding blueprint and candidate attributes. --#
        safe_values: List[str] = []
        for item in [candidate, fingerprint.firstname]:
            # Handle the case that an item is not a string
            validation = self.toolkit.identity_service.validate_name(item)
            if validation.is_failure:
                # Send the exception chain on failure.
                return ValidationResult.failure(
                    VectorFirstnameContextInspectorException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorFirstnameContextInspectorException.MSG,
                        err_code=VectorFirstnameContextInspectorException.ERR_CODE,
                        ex=validation.exception,
                    )
                )
            safe_values.append = cast(str, validation.payload)
        # Handle the case that candidate does not match the blueprint attribute
        if safe_values[0] == safe_values[1]:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorFirstnameContextInspectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorFirstnameContextInspectorException.MSG,
                    err_code=VectorFirstnameContextInspectorException.ERR_CODE,
                    ex=VectorContextConsistencyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorContextConsistencyExceptionn.MSG,
                        err_code=VectorContextConsistencyException.ERR_CODE,
                    )
                )
            )
        # --- Extract the validation payload. ---#
        firstname = safe_values[0]
        
        # --- Forward the appropriate work product to the caller. ---#
        
        # The client wants a safe VectorContext.
        if prime_extract.recipient_wants_node:
            node = VectorContext(firstname=firstname)
            payload = VectorContextCarrier(node=node)
            return ValidationResult.success(payload)
        
        # Otherwise, the client is an VectorContextBuilder that needs a Blueprint.
        blueprint = VectorContextBlueprint(firstname=firstname)
        blueprint.mark_as_validated()
        payload = VectorContextCarrier(blueprint=blueprint)
        return ValidationResult.success(payload)
