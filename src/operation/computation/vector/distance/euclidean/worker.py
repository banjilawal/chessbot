# src/operation/computation/vector/distance/euclidean/worker.py

"""
Module: operation.computation.vector.distance.euclidean.worker
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from math import sqrt
from typing import cast

from artifcat import ComputationResult
from domain import Scalar, ScalarBlueprint
from operation import DistanceComputer
from request import EuclideanDistancePermissionRequest, EuclideanDistanceRequest, ScalarBuildRequest
from transit import ScalarCarrier
from util import IdFactory, LoggingLevelRouter


class EuclideanDistance(DistanceComputer[EuclideanDistanceRequest]):
    """
    Role:
        -   Computation

    Responsibilities:
        1.  Compute the Euclidean distance between two vectors.

    Attributes:
            
    Provides:
        -   def execute(self, request: EuclideanDistanceRequest) -> ComputationResult

    Super Class:
        DistanceComputer
    """
    
    def __init__(self):
        """Args:"""
        super().__init__()
    
    @LoggingLevelRouter.monitor
    def execute(self, request: EuclideanDistanceRequest) -> ComputationResult:
        """
        calculate the Euclidean distance between two vectors.

        Action:
            1.  Send an exception chain in the ComputationResult if any of
                these conditions occur
                    - The request is not approved.
                    - The approval contains a null transaction request.
                    - The ScalarBuilder fails.
            2.  Otherwise, send the success result
        Args:
            request: EuclideanDistanceRequest
        Result:
            ComputationResult[Scalar]
        Raises:
           EuclideanDistanceException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Get work authorization. ---#
        decision = self.permitter.execute(
            candidate=EuclideanDistancePermissionRequest(
                authorization_applicant=request,
                id=IdFactory.next_id(class_name="Request")
            )
        )
        # Handle the case that the request is not authorized.
        if decision.request_is_denied:
            return ComputationResult.failure(
                EuclideanDistanceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EuclideanDistanceException.MSG,
                    err_code=EuclideanDistanceException.ERR_CODE,
                    ex=decision.exception,
                )
            )
        # --- Extract the approved request for processing. ---#
        transaction_request = decision.transaction_request
        
        # Handle the case that the transaction_request is null.
        if transaction_request is None:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=EuclideanDistanceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EuclideanDistanceException.MSG,
                    err_code=EuclideanDistanceException.ERR_CODE,
                    ex=EuclideanDistanceRequestNullException()
                )
            )
        # --- Extract the transaction participants. ---#
        u = transaction_request.u
        v = transaction_request.v
        
        # --- Perform transaction and state management work. ---#
        magnitude = cast(int, sqrt((u.y - v.y) ** 2 + (u.x - v.x) ** 2))
        # Safely build the new scalar.
        build = self.scalar_builder.execute(
            request=ScalarBuildRequest(
                id=IdFactory.next_id(class_name="Request"),
                item=ScalarCarrier(blueprint=ScalarBlueprint(magnitude=magnitude))
            )
        )
        # Handle the case that the build did not produce a result.
        if build.is_failure:
            # Send the exception chain in the denial.
            return ComputationResult.failure(
                exception=EuclideanDistanceException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EuclideanDistanceException.MSG,
                    err_code=EuclideanDistanceException.ERR_CODE,
                    ex=build.exception,
                )
            )
        # --- Forward the work distance to the caller. ---#
        value = cast(Scalar, build.payload)
        return ComputationResult.success(value)

        