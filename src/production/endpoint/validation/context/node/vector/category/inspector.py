# src/production/endpoint/validation/context/node/vector/category/inspector.py

"""
Module: production.endpoint.validation.context.node.vector.category.inspector
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, List, cast

from artifcat import ValidationResult
from domain import VectorContext, VectorContextBlueprint, VectorContextPrimeExtract, VectorType
from err import NameNullException, NullException
from production import VectorNodeContextInspector
from transit import VectorContextCarrier
from util import LoggingLevelRouter

class VectorCategoryNodeContextInspector(VectorNodeContextInspector[str]):
    """
    Role
        - Integrity, Consistency Maintenance

    Responsibilities:
        1.  Ensure an VectorContextCarrier with a category payload is safe to use.
        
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
        Assure a candidate is a safe Vector-category-Context to use or build.

        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                    -   The prime_extract is faulty.
                    -   The blueprint.category attribute is null
                    -   Either candidate or blueprint.category is flagged.
                    -   THe candidate and blueprint.category do not match.
            2.  Otherwise, encapsulate the requested product in the success result.
        Args:
            candidate: Any
            prime_extract: VectorContextPrimeExtract
        Returns:
            ValidationResult[VectorContextCarrier]
        Raises:
            VectorCategoryContextInspectorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get the PrimeExtract and Blueprint for additional processing. ---#
        fingerprint = prime_extract.reference.extract_blueprint()
        
        # Handle the case that a blueprint cannot be created.
        if fingerprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorCategoryContextInspectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorCategoryContextInspectorException.MSG,
                    err_code=VectorCategoryContextInspectorException.ERR_CODE,
                    ex=VectorContextCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorContextCarrierEmptyException.MSG,
                        err_code=VectorContextCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        # Handle the case that the category attribute is not set.
        if fingerprint.vector_type is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorCategoryContextInspectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorCategoryContextInspectorException.MSG,
                    err_code=VectorCategoryContextInspectorException.ERR_CODE,
                    ex=NameNullException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=NameNullException.MSG,
                        err_code=NameNullException.ERR_CODE,
                    )
                )
            )
        # --- Process corresponding blueprint and candidate attributes. --#
        safe_values: List[VectorType] = []
        for item in [candidate, fingerprint.vector_type]:
            # Handle the case that an item is not a string
            validation = self.toolkit.priming_validator.execute(
                candidate=item,
                target_node=VectorType,
                null_exception=NullException()
            )
            safe_values.append = cast(VectorType, validation.payload)
        # Handle the case that candidate does not match the blueprint attribute
        if safe_values[0] == safe_values[1]:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorCategoryContextInspectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorCategoryContextInspectorException.MSG,
                    err_code=VectorCategoryContextInspectorException.ERR_CODE,
                    ex=VectorContextConsistencyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorContextConsistencyExceptionn.MSG,
                        err_code=VectorContextConsistencyException.ERR_CODE,
                    )
                )
            )
        # --- Extract the validation payload. ---#
        vector_type = safe_values[0]
        
        # --- Forward the appropriate work product to the caller. ---#
        
        # The client wants a safe VectorContext.
        if prime_extract.recipient_wants_node:
            node = VectorContext(vector_type=vector_type)
            payload = VectorContextCarrier(node=node)
            return ValidationResult.success(payload)
        
        # Otherwise, the client is an VectorContextBuilder that needs a Blueprint.
        blueprint = VectorContextBlueprint(vector_type=vector_type)
        blueprint.mark_as_validated()
        payload = VectorContextCarrier(blueprint=blueprint)
        return ValidationResult.success(payload)
