# src/request/permission/attack.request.py

"""
Module: request.permission.attack.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from request import AttackRequest, ManeuverPermissionRequest


class AttackPermissionRequest(
    ManeuverPermissionRequest
):
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides AttackAuthorizer with a job.

     Attributes:

     Provides:

     Super Class:
        ManeuverPermissionRequest
     """
    
    def __init__(
            self,
            id: int,
            authorization_applicant: AttackRequest
    ):
        """
        Args:
            id: int
            authorization_applicant: AttackRequest
        """
        super().__init__(
            id=id,
            authorization_applicant=authorization_applicant,
        )
    
    
    @property
    def authorization_applicant(self) -> AttackRequest:
        return cast(AttackRequest, super().authorization_applicant)

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, AttackPermissionRequest):
            return self.id == other.id
        return False