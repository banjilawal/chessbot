# src/production/stream/endpoint/square/detector.py

"""
Module: production.stream.endpoint.sensor.square.detector
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations


from artifcat.report import CollisionReport
from artifcat import AnalysisResult
from sensor import Collision
from collection import SquareStackService
from transit.carrier import SquareCarrier
from util import LoggingLevelRouter


class SquareCollision(Collision[SquareCarrier]):
    """
     Role:
         - Collision Detection Worker
         - Consistency and Uniqueness Guarantor
         
     Responsibilities:
         1.  Report if any squares are sharing attributes which should be unique.
         
     Attributes:
     Provides:
         - detect(
                    cls,
                    attribute: Square,
                    square_stack: SquareStackService,
            ) -> CollisionReport
            
     Super:
        - Detector[T]
    """
    
    @LoggingLevelRouter.monitor
    def execute(
            self,
            attractor: SquareCarrier,
            stream: SquareStackService,
    ) -> CollisionReport:
        """
        Report if any schema member has the same id, schema or
        coord as the attribute.
        
        Action:
            1.  Send only exception chain in the CollisionReport if:
                    *   The attribute does not pass a validation check.
            2.  Otherwise, send:
                    *   The attribute.
                    *   The collision.
                    *   The exception indicating which unique property is shared.
        Args:
            attractor: SquareBlueprint
            stream: SquareStackService
        Returns:
               CollisionReport[Square]
        Raises:
            SquareIdCollisionException
            SquareNameCollisionException
            SquareCoordCollisionException
            SquareCollisionDetectorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where the attribute does not pass a validation check.
        validation_result = stream.microservice.execute.execute(attractor)
        if validation_result.is_failure:
            return AnalysisResult.failure(
                SquareCollisionDetectorException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SquareCollisionDetectorException.MSG,
                    err_code=SquareCollisionDetectorException.ERR_CODE,
                    ex=validation_result.exception
                )
            )
        # --- Loop through the collision_candidates to find matches. ---#
        
        for square in stream.items:
            # Handle the case where a candidate already has the attribute's id.
            if square.id == attractor.entity.id:
                # Return the collision details in the report.
                return CollisionReport.summary(
                    attribute_set=attractor,
                    collision=square,
                    colliding_variable=f"id",
                    collision_value=attractor.id,
                    exception=SquareIdCollisionException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=SquareIdCollisionException.MSG,
                        err_code=SquareIdCollisionException.ERR_CODE,
                    )
                )
            # Handle the case where a candidate already has the attribute's name.
            if square.name.upper() == attractor.entity.name.upper():
                # Return the collision details in the report.
                return CollisionReport.summary(
                    attribute_set=attractor,
                    collision=square,
                    colliding_variable=f"name",
                    collision_value=attractor.name,
                    exception=SquareNameCollisionException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=SquareNameCollisionException.MSG,
                        err_code=SquareNameCollisionException.ERR_CODE,
                    )
                )
            # Handle the case where a candidate already has the attribute's coord.
            if square.coord == attractor.entity.coord:
                # Return the collision details in the report.
                return CollisionReport.summary(
                    attribute_set=attractor,
                    collision=square,
                    colliding_variable=f"coord",
                    collision_value=attractor.coord,
                    exception=SquareCoordCollisionException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=SquareCoordCollisionException.MSG,
                        err_code=SquareCoordCollisionException.ERR_CODE,
                    )
                )
        # --- Send the no collisions detected report. ---#
        return CollisionReport.no_collisions(attractor)
    