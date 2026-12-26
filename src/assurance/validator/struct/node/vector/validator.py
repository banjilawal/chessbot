# src/assurance/validator/struct/node/vector/validator.py

"""
Module: assurance.validator.struct.node.vector.validator
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Dict, Optional, cast

from artifcat import ValidationResult
from assurance import NodeValidator, VectorNodeLayerToolkit
from bootstrap import VectorNodeLoader
from domain import Vector, VectorNode, VectorNodeBlueprint, VectorNodeConsumable
from err import VectorNodeValidatorException
from request import VectorValidationRequest
from transit import VectorCarrier, VectorNodeCarrier
from util import IdFactory, LoggingLevelRouter


class VectorNodeValidator(NodeValidator[VectorNode]):
    """
    Role
        -   Integrity Maintenance

    Responsibilities:
        1.  Check that a candidate is the right type of not-null Entity.
        2.  Run safety checks on structs and blueprints inside an Entity's payload.

    Attributes:
        loader: VectorNodeLoader

    Provides:
        -   def execute(candidate: Any) -> ValidationResult[VectorNode]:

    Super Class:
        NodeValidator
    """
    
    def __init__(
            self,
            loader: Optional[VectorNodeLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[VectorNodeLoader]
        """
        super().__init__(loader=loader or VectorNodeLoader())
        
    @property
    def loader(self) -> VectorNodeLoader:
        return cast(VectorNodeLoader, super().loader)
    
    @property
    def toolkit(self) -> VectorNodeLayerToolkit:
        return self.loader.toolkit
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> ValidationResult:
        """
        Certify a VectorNode's payload is either a VectorNode or a Blueprint 
        that is safe to use.

        Action:
            1.  Send an exception chain in the ValidationResult if any of the following
                occur
                    -   The request is either null or not a VectorNodeValidatorRequest.
                    -   The request's payload is either,
                            null
                            not a VectorNode
                            an empty VectorNode.
                    -   Either the vector, row, or column attributes are flagged unsafe.
            2.  Otherwise, Send a  with the correct type of payload in the success
                result.
        Args:
            candidate: Any
        Returns:
            ValidationResult[VectorNode]
        Raises:
            VectorNodeValidatorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where loader fails.
        bootstrap = self.loader.execute(candidate)
        if bootstrap.is_failure:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeValidatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeValidatorException.MSG,
                    err_code=VectorNodeValidatorException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Get the Consumable and Blueprint for additional processing. ---#
        extract = cast(VectorNodeConsumable, bootstrap.payload)
        carrier = extract.reference
        fingerprint = carrier.extract_blueprint()
        
        # Handle the case where the blueprint is null.
        if fingerprint is None:
            # Send the exception chain on failure.
            return ValidationResult.failure(
                VectorNodeValidatorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeValidatorException.MSG,
                    err_code=VectorNodeValidatorException.ERR_CODE,
                    ex=VectorNodeCarrierEmptyException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNodeCarrierEmptyException.MSG,
                        err_code=VectorNodeCarrierEmptyException.ERR_CODE,
                    )
                )
            )
        # Handle the case where the not_null content is not a Vector
        content = fingerprint.content
        if content is not None:
            vector_validation = self.toolkit.dependency.vector.concrete_extractor(
                request=VectorValidationRequest(
                    item=VectorCarrier(model=content),
                    id=IdFactory.next_id(class_name="ValidationRequest"),
                )
            )
            if vector_validation.is_failure:
                # Send the exception chain on failure.
                return ValidationResult.failure(
                    VectorNodeValidatorException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNodeValidatorException.MSG,
                        err_code=VectorNodeValidatorException.ERR_CODE,
                        ex=vector_validation.exception
                    )
                )
            vector = vector_validation.payload
            content = vector
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        next_node = fingerprint.next
        previous_node = fingerprint.previous
        
        # --- FORWARD_THE_APPROPRIATE_WORK_PRODUCT_TO_THE_CALLER. ---#
        
        # The client wants a safe VectorNode.
        if extract.recipient_wants_concrete:
            model = VectorNode(
                content=content,
                next=next_node,
                previous=previous_node,
            )
            payload = VectorNodeCarrier(model=model)
            return ValidationResult.success(payload)
        # Otherwise, the client is a TeamBuilder that needs a Blueprint.
        blueprint = VectorNodeBlueprint(
            content=content,
            next=next_node,
            previous=previous_node,
        )
        blueprint.mark_as_validated()
        payload = VectorNodeCarrier(blueprint=blueprint)
        return ValidationResult.success(payload)
    
    
