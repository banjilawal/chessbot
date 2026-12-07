# src/request/permission/computation/projection/axis/north/request.py

"""
Module: request.permission.computation.projection.axis.north.request
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import AxisDelta, Vector, VectorNode
from request import AxisProjectionPermissionRequest, AxisProjectionRequest, NorthAxisProjectionRequest
from util import IdFactory


class NorthAxisProjectionPermissionRequest:
    """
     Role:
         -  Messaging

     Responsibilities:
        1.  Provides ComputationAuthorizer with a job.

     Attributes:

     Provides:
            -   def execute(
                        origin: VectorNode,
                        delta: Vector = AxisDelta.NORTH.vector,
                ) -> AxisProjectionPermissionRequest

     Super Class:
     """
    

    def __init__(self,):
        pass
        

    
    @property
    def authorization_applicant(self) -> NorthAxisProjectionRequest:
        return cast(NorthAxisProjectionRequest, super().authorization_applicant)

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, AxisProjectionPermissionRequest):
            return self.id == other.id
        return False