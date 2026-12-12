# src/bootstrap/authorization/crud/insertion/append/vector/loader.py

"""
Module: bootstrap.authorization.crud.insertion.append.vector.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Dict, Optional, cast

from artifcat import VectorNodeAppendDecision, VectorNodeAppendDecision
from bootstrap import NodeAppendAuthorizationLoader
from collection import VectorNodeChain
from domain import VectorNode
from err import (
    VectorNodeAppendPermissionRequestNullException, VectorNodeChainNullException,
    VectorNodeAppendAuthorizationLoaderException
)
from microservice import VectorNodeValidationService
from request import (
    VectorNodeAppendPermissionRequest, AppendVectorNodeRequest, VectorNodeValidationRequest
)
from transit import VectorNodeCarrier
from util import IdFactory, LoggingLevelRouter


class VectorNodeAppendAuthorizationLoader(
    NodeAppendAuthorizationLoader[
        VectorNodeAppendPermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a CrudAuthorization module.

    Attributes:
        validation_service: VectorNodeValidationService

    Super Class:
        InsertionAuthorizationLoader
    """
    _validation_service: VectorNodeValidationService
    
    def __init__(
            self,
            validation_service: Optional[VectorNodeValidationService] | None = None,
    ):
        """
        Args:
            validation_service: Optional[VectorNodeValidationService]
        """
        super().__init__(validation_service=validation_service or VectorNodeValidationService())
    
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> VectorNodeAppendDecision:
        """
        Checks if the Request is the right type.

        Action:
            1.  Send an exception chain in the Decision denial if any of the following
                occur.
                    -   The candidate is null or the wrong type.
                    -   The bundled transaction_request is null or the wrong type.
                    -   There is an error with transaction_request.collection
                    -   Validating transaction_request.item fails.
            2.  Otherwise, send an approval.
        Args:
            candidate: VectorNodeAppendPermissionRequest
        Returns:
           Decision
        Raises:
            VectorNodeAppendAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=VectorNodeAppendPermissionRequest,
            null_exception=VectorNodeAppendPermissionRequestNullException()
        )
        # Handle the case that priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return VectorNodeAppendDecision.denial(
                exception=VectorNodeAppendAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeAppendAuthorizationLoaderException.MSG,
                    err_code=VectorNodeAppendAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(
            VectorNodeAppendPermissionRequest,
            priming.payload,
        )
        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant,
            target_model=AppendVectorNodeRequest,
            null_exception=AppendVectorNodeRequestNullException()
        )
        # Handle the case that the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send the exception chain in the denial.
            return VectorNodeAppendDecision.denial(
                exception=VectorNodeAppendAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeAppendAuthorizationLoaderException.MSG,
                    err_code=VectorNodeAppendAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(AppendVectorNodeRequest, applicant_signature.payload)
    
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case that either id is unsafe.
            id_validation = self.number_validator.execute(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return VectorNodeAppendDecision.denial(
                    exception=VectorNodeAppendAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNodeAppendAuthorizationLoaderException.MSG,
                        err_code=VectorNodeAppendAuthorizationLoaderException.ERR_CODE,
                        ex=id_validation.exception
                    )
                )
            values.append(cast(int, id_validation.payload))
        # --- Log the ids. ---#
        id_table = {
            "permission_id": values[0],
            "transaction_id": values[1],
        }
        # --- PROCESS_THE_TARGET_COLLECTION_ATTRIBUTE. ---#
        collection_validation = self.priming_validator.execute(
            candidate=applicant.collection,
            target_model=VectorNodeChain,
            null_exception=VectorNodeChainNullException()
        )
        # Handle the case that the collection is broken.
        if collection_validation.is_failure:
            # Send an exception chain in the denial.
            return VectorNodeAppendDecision.denial(
                exception=VectorNodeAppendAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeAppendAuthorizationLoaderException.MSG,
                    err_code=VectorNodeAppendAuthorizationLoaderException.ERR_CODE,
                    ex=collection_validation.exception
                )
            )
        # --- PROCESS_THE_INSERTION_ITEM_ATTRIBUTE. ---#
        item_validation = self._validation_service.concrete_extractor.execute(
            candidate=applicant.item
        )
        # Handle the case that the applicant is not Vector.
        if item_validation.is_failure:
            # Send an exception chain in the denial.
            return VectorNodeAppendDecision.denial(
                exception=VectorNodeAppendAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeAppendAuthorizationLoaderException.MSG,
                    err_code=VectorNodeAppendAuthorizationLoaderException.ERR_CODE,
                    ex=item_validation.exception,
                )
            )
        # --- PROCESS_THE_INSERTION_OFFSET_ATTRIBUTE. ---#
        offset_validation = self.number_validator.execute(
            applicant.offset
        )
        # Handle the case that the offset gets flagged.
        if offset_validation.is_failure:
            # Send an exception chain in the denial.
            return VectorNodeAppendDecision.denial(
                exception=VectorNodeAppendAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeAppendAuthorizationLoaderException.MSG,
                    err_code=VectorNodeAppendAuthorizationLoaderException.ERR_CODE,
                    ex=offset_validation.exception,
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        offset = cast(int, offset_validation.payload)
        item = cast(VectorNode, item_validation.payload)
        collection = cast(VectorNodeChain, collection_validation.payload)
        
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = AppendVectorNodeRequest(
            item=item,
            offset=offset,
            collection=collection,
            id=id_table["applicant_id"],
        )
        permission_request = VectorNodeAppendPermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=approved_applicant,
        )
        
        # --- FORWARD_THE_APPROVAL. ---#
        return VectorNodeAppendDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )
