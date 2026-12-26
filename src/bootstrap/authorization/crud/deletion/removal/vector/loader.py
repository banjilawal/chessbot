# src/bootstrap/authorization/crud/deletion/vector/loader.py

"""
Module: bootstrap.authorization.crud.deletion.vector.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Dict, Optional, cast

from artifcat import VectorNodeRemovalDecision
from bootstrap import NodeRemovalAuthorizationLoader
from collection import VectorNodeChain
from domain import VectorContext, VectorNode
from err import (
    PermissionRequestNullException, VectorNodeChainNullException, VectorNodeRemovalAuthorizationLoaderException,
    VectorNodeRemovalRequestNullException
)
from microservice import VectorContextValidationService, VectorNodeValidationService
from request import VectorNodeRemovalPermissionRequest, VectorNodeRemovalRequest

from util import IdFactory, LoggingLevelRouter


class VectorNodeRemovalAuthorizationLoader(
    NodeRemovalAuthorizationLoader[
        VectorNodeRemovalPermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a CrudAuthorization module.

    Attributes:
        validation_service: VectorContextValidationService

    Super Class:
        NodeAuthorizationLoader
    """
    
    def __init__(
            self,
            validation_service: Optional[VectorContextValidationService] | None = None,
    ):
        """
        Args:
            validation_service: Optional[VectorContextValidationService]
        """
        super().__init__(validation_service=validation_service or VectorContextValidationService())
    
    @property
    def validation_service(self) -> VectorContextValidationService:
        return cast(VectorContextValidationService, super().validation_service)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> VectorNodeRemovalDecision:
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
            candidate: VectorNodeRemovalPermissionRequest
        Returns:
           Decision
        Raises:
            VectorNodeRemovalAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=VectorNodeRemovalPermissionRequest,
            null_exception=PermissionRequestNullException()
        )
        # Handle the case where priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return VectorNodeRemovalDecision.denial(
                exception=VectorNodeRemovalAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeRemovalAuthorizationLoaderException.MSG,
                    err_code=VectorNodeRemovalAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(
            VectorNodeRemovalPermissionRequest, 
            priming.payload,
        )
        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant,
            target_model=VectorNodeRemovalRequest,
            null_exception=VectorNodeRemovalRequestNullException()
        )
        # Handle the case where the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send the exception chain in the denial.
            return VectorNodeRemovalDecision.denial(
                exception=VectorNodeRemovalAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeRemovalAuthorizationLoaderException.MSG,
                    err_code=VectorNodeRemovalAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(VectorNodeRemovalRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case where either id is unsafe.
            id_validation = self.number_validator.execute(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return VectorNodeRemovalDecision.denial(
                    exception=VectorNodeRemovalAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=VectorNodeRemovalAuthorizationLoaderException.MSG,
                        err_code=VectorNodeRemovalAuthorizationLoaderException.ERR_CODE,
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
        # Handle the case where the collection is broken.
        if collection_validation.is_failure:
            # Send the exception chain in the denial.
            return VectorNodeRemovalDecision.denial(
                exception=VectorNodeRemovalAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeRemovalAuthorizationLoaderException.MSG,
                    err_code=VectorNodeRemovalAuthorizationLoaderException.ERR_CODE,
                    ex=collection_validation.exception
                )
            )
        # --- PROCESS_THE_REMOVAL_CONTEXT_ATTRIBUTE. ---#
        context_validation = self.validation_service.concrete_extractor.execute(
            candidate=applicant.context
        )
        # Handle the case where the transaction_request.item is not a valid VectorContext
        if context_validation.is_failure:
            # Send the exception chain in the denial.
            return VectorNodeRemovalDecision.denial(
                exception=VectorNodeRemovalAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeRemovalAuthorizationLoaderException.MSG,
                    err_code=VectorNodeRemovalAuthorizationLoaderException.ERR_CODE,
                    ex=context_validation.exception,
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        context = cast(VectorContext, context_validation.payload)
        collection = cast(VectorNodeChain, collection_validation.payload)
        
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        transaction_request = VectorNodeRemovalRequest(
            id=id_table["transaction_id"],
            context=context,
            collection=collection,
        )
        permission_request = VectorNodeRemovalPermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=transaction_request,
        )
        # --- FORWARD_THE_APPROVAL. ---#
        return VectorNodeRemovalDecision.grant(
            permission_request=permission_request,
            transaction_request=transaction_request,
        )