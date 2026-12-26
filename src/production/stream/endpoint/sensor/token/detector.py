# src/production/stream/endpoint/detector.py

"""
Module: production.stream.endpoint.production.stream.endpoint.detector
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


from artifcat.report import CollisionReport
from sensor import Collision
from collection import TokenStackService
from transit.carrier import TokenCarrier
from util import LoggingLevelRouter



class TokenCollision(Collision[TokenCarrier]):
    """
     Role:
         - Collision Detection Worker
         - Consistency and Uniqueness Guarantor
         
     Responsibilities:
         1.  Report if any tokens are sharing attributes which should be unique.
         
     Attributes:
     Provides:
         - detect(
                    cls,
                    attribute: Token,
                    token_stack: TokenStackService,
            ) -> CollisionReport
            
     Super:
    """
    
    @LoggingLevelRouter.monitor
    def execute(
            self,
            attractor: TokenCarrier,
            stream: TokenStackService,
    ) -> CollisionReport:
        """
        Report if any schema member has the same id, designation or
        home_square_name as the attribute.
        
        Action:
            1.  Send only exception chain in the CollisionReport if:
                    *   The attribute does not pass a validation check.
            2.  Otherwise, send:
                    *   The attribute.
                    *   The collision.
                    *   The exception indicating which unique property is shared.
        Args:
            attribute: TokenBlueprint
            stream: TokenStackService
            identity_service: IdentityService
            priming_validator: PrimingValidator
        Returns:
               CollisionReport[Token]
        Raises:
            TokenIdCollisionException
            TokenDesignationCollisionException
            TokenHomeSquareCollisionException
            TokenCollisionDetectionException
        """
        method = f"{self.__class__.__name__}.execute"
        # --- Loop through the collision_candidates to find matches. ---#
        
        for item in stream.items:
            # Handle the case where a token already has the attribute's id.
            if item.id == attractor.entity.id:
                # Return the collision details in the report.
                return CollisionReport.summary(
                    collision=item,
                    attribute_set=attractor,
                    colliding_variable="id",
                    collision_value=item.id,
                    exception=TokenIdCollisionException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=TokenIdCollisionException.MSG,
                        err_code=TokenIdCollisionException.ERR_CODE,
                    )
                )
            # Handle the case where a token already has the attribute's id.
            if item.name.upper() == attractor.entity.name.upper():
                # Return the collision details in the report.
                return CollisionReport.summary(
                    collision=item,
                    attribute_set=attractor,
                    colliding_variable="designation",
                    collision_value=item.name,
                    exception=TokenNameCollisionException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=TokenNameCollisionException.MSG,
                        err_code=TokenNameCollisionException.ERR_CODE,
                    )
                )
            # Handle the case where the attribute shares its home_square_name with a collision_candidates member.
            if item.home_square.name.upper() == attractor.entity.formation.home_square_name.upper():
                # Return the collision, designation, and the exception.
                return CollisionReport.summary(
                    collision=item,
                    attribute_set=attractor,
                    colliding_variable="home_square",
                    collision_value=item.home_square,
                    exception=HomeSquareCollisionException(
                        cls_mthd=method,
                        cls_name=self.__class__.__name__,
                        msg=HomeSquareCollisionException.MSG,
                        err_code=HomeSquareCollisionException.ERR_CODE,
                    )
                )
        # --- Send the no collisions detected report. ---#
        return CollisionReport.no_collisions(attractor)
    