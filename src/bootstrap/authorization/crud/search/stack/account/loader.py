# src/bootstrap/authorization/crud/search/account/loader.py

"""
Module: bootstrap.authorization.crud.search.account.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Dict, Optional, cast

from artifcat import AccountSearchDecision
from bootstrap import SearchAuthorizationLoader
from collection import AccountStack
from domain import AccountContext
from err import (
    PermissionRequestNullException, AccountStackNullException, AccountSearchAuthorizationLoaderException,
    AccountSearchRequestNullException
)
from microservice import AccountContextValidationService
from request import AccountSearchPermissionRequest, AccountSearchRequest
from util import LoggingLevelRouter


class AccountSearchAuthorizationLoader(
    SearchAuthorizationLoader[
        AccountSearchPermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a CrudAuthorization module.

    Attributes:
        validation_service: AccountContextValidationService

    Super Class:
        SearchAuthorizationLoader
    """
    
    def __init__(
            self,
            validation_service: Optional[AccountContextValidationService] | None = None,
    ):
        """
        Args:
            validation_service: Optional[AccountContextValidationService]
        """
        super().__init__(validation_service=validation_service or AccountContextValidationService())
    
    @property
    def validation_service(self) -> AccountContextValidationService:
        return cast(AccountContextValidationService, super().validation_service)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> AccountSearchDecision:
        """
        Checks if the Request is the right type.

        Action:
            1.  Send an exception stack in the Decision denial if any of the following
                occur.
                    -   The candidate is null or the wrong type.
                    -   The bundled transaction_request is null or the wrong type.
                    -   There is an error with transaction_request.collection
                    -   Validating transaction_request.item fails.
            2.  Otherwise, send an approval.
        Args:
            candidate: AccountSearchPermissionRequest
        Returns:
           Decision
        Raises:
            AccountSearchAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=AccountSearchPermissionRequest,
            null_exception=PermissionRequestNullException()
        )
        # Handle the case that priming is not completed.
        if priming.is_failure:
            # Send the exception stack in the denial.
            return AccountSearchDecision.denial(
                exception=AccountSearchAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountSearchAuthorizationLoaderException.MSG,
                    err_code=AccountSearchAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(AccountSearchPermissionRequest, priming.payload)
        
        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant,
            target_model=AccountSearchRequest,
            null_exception=AccountSearchRequestNullException()
        )
        # Handle the case that the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send the exception stack in the denial.
            return AccountSearchDecision.denial(
                exception=AccountSearchAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountSearchAuthorizationLoaderException.MSG,
                    err_code=AccountSearchAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(AccountSearchRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case that either id is unsafe.
            id_validation = self.number_validator.execute(value)
            if id_validation.is_failure:
                # Send the exception stack in the denial.
                return AccountSearchDecision.denial(
                    exception=AccountSearchAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountSearchAuthorizationLoaderException.MSG,
                        err_code=AccountSearchAuthorizationLoaderException.ERR_CODE,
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
            target_model=AccountStack,
            null_exception=AccountStackNullException()
        )
        # Handle the case that the collection is broken.
        if collection_validation.is_failure:
            # Send the exception stack in the denial.
            return AccountSearchDecision.denial(
                exception=AccountSearchAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountSearchAuthorizationLoaderException.MSG,
                    err_code=AccountSearchAuthorizationLoaderException.ERR_CODE,
                    ex=collection_validation.exception
                )
            )
        # --- PROCESS_THE_SEARCH_CONTEXT_ATTRIBUTE. ---#
        context_validation = self.validation_service.concrete_extractor.execute(
            candidate=applicant.context
        )
        # Handle the case that the transaction_request.item is not a valid AccountContext
        if context_validation.is_failure:
            # Send the exception stack in the denial.
            return AccountSearchDecision.denial(
                exception=AccountSearchAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountSearchAuthorizationLoaderException.MSG,
                    err_code=AccountSearchAuthorizationLoaderException.ERR_CODE,
                    ex=context_validation.exception,
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        context = cast(AccountContext, context_validation.payload)
        collection = cast(AccountStack, collection_validation.payload)
        
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        transaction_request = AccountSearchRequest(
            id=id_table["transaction_id"],
            context=context,
            collection=collection,
        )
        permission_request = AccountSearchPermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=transaction_request,
        )
        # --- FORWARD_THE_APPROVAL. ---#
        return AccountSearchDecision.grant(
            permission_request=permission_request,
            transaction_request=transaction_request,
        )