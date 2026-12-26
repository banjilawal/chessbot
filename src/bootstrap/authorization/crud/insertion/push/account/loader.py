# src/bootstrap/authorization/crud/insertion/push/account/loader.py

"""
Module: bootstrap.authorization.crud.insertion.push.account.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import AccountPushDecision, AccountPusherDecision
from bootstrap import PushAuthorizationLoader
from collection import AccountStack
from domain import Account
from err import (
    AccountPushAuthorizationLoaderException, AccountPushPermissionRequestNullException,
    AccountPushRequestNullException, AccountStackNullException, AccountPusherAuthorizationLoaderException
)
from microservice import AccountValidationService
from request import AccountPushPermissionRequest, AccountPushRequest
from util import LoggingLevelRouter


class AccountPushAuthorizationLoader(
    PushAuthorizationLoader[
        AccountPushPermissionRequest
    ]
):
    """
    Role:
        -   Process Bootstrapper

    Responsibilities:
        1.  Ensure the correct Request type is loaded into a CrudAuthorization module.

    Attributes:
        validation_service: AccountValidationService

    Super Class:
        InsertionAuthorizationLoader
    """
    
    def __init__(
            self,
            validation_service: Optional[AccountValidationService] | None = None,
    ):
        """
        Args:
            validation_service: Optional[AccountValidationService]
        """
        super().__init__(validation_service=validation_service or AccountValidationService())
        
    @property
    def validation_service(self) -> AccountValidationService:
        return cast(AccountValidationService, super().validation_service)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> AccountPushDecision:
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
            candidate: AccountPushPermissionRequest
        Returns:
           Decision
        Raises:
            AccountPushAuthorizationLoaderException
        """
        method = f"{self.__class__.__name__}.execution"
        
        # --- RUN_THE_EXECUTION_PRIMING ---#
        priming = self.priming_validator.execute(
            candidate=candidate,
            target_model=AccountPushPermissionRequest,
            null_exception=AccountPushPermissionRequestNullException()
        )
        # Handle the case where priming is not completed.
        if priming.is_failure:
            # Send the exception chain in the denial.
            return AccountPushDecision.denial(
                exception=AccountPushAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountPushAuthorizationLoaderException.MSG,
                    err_code=AccountPushAuthorizationLoaderException.ERR_CODE,
                    ex=priming.exception
                )
            )
        # --- Cast the candidate to a permission_form for additional processing. ---#
        permission_form = cast(AccountPushPermissionRequest, priming.payload)
        
        # --- AQUIRE_THE_APPLICANT_SIGNATURE ---#
        applicant_signature = self.priming_validator.execute(
            candidate=permission_form.authorization_applicant,
            target_model=AccountPushRequest,
            null_exception=AccountPushRequestNullException()
        )
        # Handle the case where the applicant signature is wrong.
        if applicant_signature.is_failure:
            # Send an exception chain in the denial.
            return AccountPushDecision.denial(
                exception=AccountPushAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountPushAuthorizationLoaderException.MSG,
                    err_code=AccountPushAuthorizationLoaderException.ERR_CODE,
                    ex=applicant_signature.exception,
                )
            )
        # --- Cast applicant transaction to inspect its fields. ---#
        applicant = cast(AccountPushRequest, applicant_signature.payload)
        
        # --- PROCESS_THE_REQUEST_ID_ATTRIBUTES. ---#
        values = []
        for value in [permission_form.id, applicant.id]:
            # Handle the case where either id is unsafe.
            id_validation = self.identity_service.validate_id(value)
            if id_validation.is_failure:
                # Send the exception chain in the denial.
                return AccountPushDecision.denial(
                    exception=AccountPushAuthorizationLoaderException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=AccountPushAuthorizationLoaderException.MSG,
                        err_code=AccountPushAuthorizationLoaderException.ERR_CODE,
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
        # Handle the case where the collection is broken.
        if collection_validation.is_failure:
            # Send an exception chain in the denial.
            return AccountPushDecision.denial(
                exception=AccountPushAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountPushAuthorizationLoaderException.MSG,
                    err_code=AccountPushAuthorizationLoaderException.ERR_CODE,
                    ex=collection_validation.exception
                )
            )
        # --- PROCESS_THE_INSERTION_ITEM_ATTRIBUTE. ---#
        item_validation = self._validator.concrete_extractor.execute(
            candidate=applicant.item
        )
        # Handle the case where applicant.item is unsafe.
        if item_validation.is_failure:
            # Send an exception chain in the denial.
            return AccountPusherDecision.denial(
                exception=AccountPusherAuthorizationLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AccountPushAuthorizationLoaderException.MSG,
                    err_code=AccountPushAuthorizationLoaderException.ERR_CODE,
                    ex=item_validation.exception,
                )
            )
        # --- EXTRACT_THE_VALIDATION_PAYLOADS. ---#
        item = cast(Account, item_validation.payload)
        collection = cast(AccountStack, collection_validation.payload)
        
        # --- PREPARE_THE_TRANSACTION_FORWARDING. ---#
        approved_applicant = AccountPushRequest(
            item=item,
            collection=collection,
            id=id_table["applicant_id"],
        )
        permission_request = AccountPushPermissionRequest(
            id=id_table["permission_id"],
            authorization_applicant=approved_applicant,
        )
        
        # --- FORWARD_THE_APPROVAL. ---#
        return AccountPushDecision.grant(
            transaction_request=approved_applicant,
            permission_request=permission_request,
        )