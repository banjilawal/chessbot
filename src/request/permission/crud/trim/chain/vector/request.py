# src/request/permission/crud/trim/chain/vector/request.py

"""
Module: request.permission.crud.trim.chain.vector.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from request import ChainTrimPermissionRequest, VectorNodeChainTrimRequest


class VectorNodeChainTrimPermissionRequest(
    ChainTrimPermissionRequest[
        VectorNodeChainTrimRequest
    ]
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides a VectorNodeChainTrimPermitter with job details.

     Attributes:
         authorization_applicant: : VectorNodeChainTrimRequest

     Provides:

     Super Class:
        ChainTrimPermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: VectorNodeChainTrimRequest,
    ):
        """
        Args:
            id: int
            authorization_applicant: VectorNodeChainTrimRequest
        """
        super().__init__(
            id=id, 
            authorization_applicant=authorization_applicant,
        )