# src/authorization/crud/search/node/vector.py

"""
Module: authorization.crud.search.node.vector
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import VectorSearchDecision
from authorization import SearchPermitter
from bootstrap import VectorSearchAuthorizationLoader
from err import VectorSearchPermitterException
from request import VectorSearchPermissionRequest, VectorSearchRequest
from util import LoggingLevelRouter


class VectorSearchPermitter(
    SearchPermitter[VectorSearchPermissionRequest]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Forward a searchDecision about an VectorSearchPermissionRequest to an
            VectorSearchPermitter.

    Attributes:
        loader: SearchAuthorizationLoader
        
    Provides:
        -   def execute(request: VectorSearchPermissionRequest) -> SearchDecision

    Super Class:
        SearchPermitter
    """

    
    def __init__(
            self, loader: Optional[VectorSearchAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[VectorSearchAuthorizationLoader]
        """
        super().__init__(loader=loader or VectorSearchAuthorizationLoader())
        
    @property
    def loader(self) -> VectorSearchAuthorizationLoader:
        return cast(VectorSearchAuthorizationLoader, super().loader)

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> VectorSearchDecision:
        """
        Grant permission for a stack search.
        
        Action:
            1.  Send an exception chain in the SearchDecision if any of the following occur
                    -   The loader cannot bootstrap the process.
                    -   The permission_request or transaction_request are null.
            2.  Otherwise, send an approval searchDecision.
        Args:
            candidate: Any
        Returns:
           SearchDecision
        Raises:
            VectorSearchPermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where loader does not bootstrap the process.
        bootstrap = self.loader.execute(candidate=candidate)
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return VectorSearchDecision.denial(
                exception=VectorSearchPermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorSearchPermitterException.MSG,
                    err_code=VectorSearchPermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- EXTRACT_THE_TRANSACTION_REQUEST_FOR_ADDITIONAL_PROCESSING ---#
        permission_form = cast(VectorSearchPermissionRequest, bootstrap.permission_request)
        applicant = cast(VectorSearchRequest, bootstrap.transaction_request)
        # Get the ids
        form_id = permission_form.id
        applicant_id = applicant.id
        # Get the applicant information
        context = applicant.context
        collection = applicant.collection
        
        # --- Otherwise prepare an approval of the transaction. ---#
        transaction_request = VectorSearchRequest(
            id=applicant_id,
            context=context,
            collection=collection,
        )
        permission_request = VectorSearchPermissionRequest(
            id=form_id,
            authorization_applicant=transaction_request,
        )
        # --- FORWARD_THE_TRANSACTION_APPROVAL ---#
        return VectorSearchDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        