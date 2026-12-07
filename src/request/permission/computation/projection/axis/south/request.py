# src/request/permission/computation/projection/axis/south/request.py

"""
Module: request.permission.computation.projection.axis.south.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import AxisDelta, Vector, VectorNode
from request import AxisProjectionPermissionRequest, AxisProjectionRequest, SouthAxisProjectionRequest
from util import IdFactory


class SouthAxisProjectionPermissionRequest:
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:

     Provides:
            -   def execute(
                        origin: VectorNode,
                        delta: Vector = AxisDelta.SOUTH.vector,
                ) -> AxisProjectionPermissionRequest

     Super Class:
     """
    

    def __init__(self,):
        pass
        

    
    @property
    def authorization_applicant(self) -> SouthAxisProjectionRequest:
        return cast(SouthAxisProjectionRequest, super().authorization_applicant)

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, AxisProjectionPermissionRequest):
            return self.id == other.id
        return False