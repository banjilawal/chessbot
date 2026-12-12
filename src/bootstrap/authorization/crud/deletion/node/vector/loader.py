# src/bootstrap/authorization/crud/deletion/vector/loader.py

"""
Module: bootstrap.authorization.crud.deletion.vector.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import VectorNodeRemovalDecision
from bootstrap import NodeRemovalAuthorizationLoader
from collection import VectorNodeChain
from domain import VectorContext, VectorNode
from err import (
    PermissionRequestNullException, VectorChainNullException, VectorNodeRemovalAuthorizationLoaderException,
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
        
        # Handle the case that priming is not completed.
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=VectorNodeRemovalPermissionRequest,
            null_exception=PermissionRequestNullException()
        )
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
        # --- Cast the candidate to a permission_request for additional processing. ---#
        form = cast(
            VectorNodeRemovalPermissionRequest,
            priming.payload,
        )
        # Handle the case that permission_request.payload gets flagged.
        permission_payload_validation = self.priming_validator.execute(
            candidate=form.authorization_applicant,
            target_model=VectorNodeRemovalRequest,
            null_exception=VectorNodeRemovalRequestNullException()
        )
        if permission_payload_validation.is_failure:
            # Send the exception chain in the denial.
            return VectorNodeRemovalDecision.denial(
                exception=VectorNodeRemovalAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorNodeRemovalAuthorizationLoaderException.MSG,
                    err_code=VectorNodeRemovalAuthorizationLoaderException.ERR_CODE,
                    ex=permission_payload_validation.exception
                )
            )
        # --- Cast permission_payload to an VectorNodeRemovalRequest for field validation. ---#
        applicant = cast(VectorNodeRemovalRequest, permission_payload_validation.payload)
        # Handle the case that the collection has an error.
        collection_validation = self.priming_validator.execute(
            candidate=applicant.collection,
            target_model=VectorNodeChain,
            null_exception=VectorChainNullException(),
        )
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
        # Handle the case that the transaction_request.item is not a valid vector.
        context_validation = self.validation_service.concrete_extractor.execute(
            candidate=applicant.context
        )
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
        
        # --- Prepare an approval of the transaction. ---#
        transaction_request = VectorNodeRemovalRequest(
            id=applicant.id,
            context=context,
            collection=collection,
        )
        permission_request = VectorNodeRemovalPermissionRequest(
            id=form.id,
            authorization_applicant=transaction_request,
        )
        # --- Forward the approval. ---#
        return VectorNodeRemovalDecision.grant(
            permission_request=permission_request,
            transaction_request=transaction_request,
        )