# src/authorization/crud/insertion/add/vector.py

"""
Module: authorization.crud.insertion.add.vector
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional, cast

from artifcat import VectorNodeAppendDecision
from authorization import NodeAppendPermitter
from bootstrap import VectorNodeAppendAuthorizationLoader
from request import AppendVectorNodePermissionRequest, AppendVectorNodeRequest
from util import LoggingLevelRouter


class VectorNodeAppendPermitter(NodeAppendPermitter[AppendVectorNodePermissionRequest]):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a decision about an AppendVectorNodePermissionRequest.

    Attributes:
        loader: AddAuthorizationLoader
        collision_manager: VectorCollisionManager
        
    Provides:
        -   def execute(request: AppendVectorNodePermissionRequest) -> AddVectorNodeDecision

    Super Class:
        AddPermitter
    """

    def __init__(
            self,
            loader: Optional[VectorNodeAppendAuthorizationLoader] | None = None,
    ):
        """
        Args:
            loader: Optional[AddAuthorizationLoader]
        """
        super().__init__(
            loader=loader or VectorNodeAppendAuthorizationLoader(),
        )
    
    @property
    def loader(self) -> VectorNodeAppendAuthorizationLoader:
        return cast(VectorNodeAppendAuthorizationLoader, super().loader)
    

    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> VectorNodeAppendDecision:
        """
        Grant permission for a stack add.
        
        Action:
            1.  Send an exception chain in the InsertionDecision if the request
                cannot be loaded.
            2.  Return a do_nothing when the item already exists.
            3.  Otherwise, send an approval decision.
        Args:
            candidate: Any
        Returns:
           AddVectorNodeDecision
        Raises:
            AddVectorNodePermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where loader does not bootstrap the process.
        bootstrap = self.loader.execute(candidate=candidate)
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return VectorNodeAppendDecision.denial(
                exception=AddVectorNodePermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AddVectorNodePermitterException.MSG,
                    err_code=AddVectorNodePermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Extract the transaction_request for processing. ---#
        permission_form = cast(AppendVectorNodePermissionRequest, bootstrap.permission_request)
        applicant = cast(AppendVectorNodeRequest, bootstrap.transaction_request)
        
        # Get the ids
        form_id = permission_form.id
        applicant_id = applicant.id
        # Get the applicant information
        item = applicant.item
        collection = applicant.collection
 
        # --- Otherwise prepare an approval of the transaction. ---#
        transaction_request = AppendVectorNodeRequest(
            id=applicant_id,
            item=item,
            collection=collection,
        )
        permission_request = AppendVectorNodePermissionRequest(
            id=form_id,
            authorization_applicant=transaction_request,
        )
        # --- FORWARD_THE_TRANSACTION_APPROVAL ---#
        return VectorNodeAppendDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        