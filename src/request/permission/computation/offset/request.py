# src/request/permission/computation/offset/request.py

"""
Module: request.permission.computation.offset.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from collection import VectorBasis
from domain import Offset, VectorNode
from request import ComputationPermissionRequest, BatchOffsetRequest
from util import IdFactory


class BatchOffsetPermissionRequest(
    ComputationPermissionRequest[
        BatchOffsetRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:
        id: int
        authorization_applicant: BatchOffsetRequest

     Provides:

     Super Class:
        ComputationPermissionRequest
     """
    
    def __init__(
            self,
            id: int, 
            authorization_applicant: BatchOffsetRequest
    ):
        """
        Args:
            id: int
            authorization_applicant: BatchOffsetRequest
        """
        super().__init__(
            id=id, 
            authorization_applicant=authorization_applicant,
        )
        
    @property
    def applicant(self) -> BatchOffsetRequest:
        return cast(BatchOffsetRequest, super().authorization_applicant)

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, BatchOffsetPermissionRequest):
            return self.id == other.id
        return False