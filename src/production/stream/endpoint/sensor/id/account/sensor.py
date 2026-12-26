# src/production/stream/endpoint/id/account/sensor.py

"""
Module: production.stream.endpoint.sensor.id.account.sensor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from artifcat import CollisionReport
from collection import AccountStack
from domain import Account, AccountContext
from environment import IdSensor
from err import AccountIdSensorException, DuplicateAccountIdException
from util import LoggingLevelRouter


class AccountIdSensor(IdSensor[Account]):
    """
    Role:
        -   Sensor

    Responsibilities:
        1.  Detect if an AccountId has already been used.

    Attributes:

    Provides:
        -   def execute(attribute: int, stream: AccountStack) -> CollisionReport

    Super Class:
        IdSensor
    """

    @LoggingLevelRouter.monitor
    def execute(self, attribute: int, stream: AccountStack) -> CollisionReport:
        """
        Detect if the attribute_id exists in the AccountStack

        Action:
            1.  Send an exception chain in the report if an Account in the
                stream hits the attribute id.
            2.  Otherwise, report the attractor is unique.
        Args:
            attribute: int
            stream: AccountStack
        Result:
            CollisionReport
        Raises:
            AccountIdSensorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Run the stream ---#
        matches = [item for item in stream.items if item.id == attribute]
        
        # Handle the case where no particle hits the attribute.
        if len(matches) == 0:
            return CollisionReport.empty()
        # Otherwise report a collision.
        particle = matches[0]
        context = AccountContext(id=attribute)
        return CollisionReport.collision(
            context=context,
            particle=particle,
            exception=AccountIdSensorException(
                cls_mthd=method,
                cls_name=self.__class__.__name__,
                msg=AccountIdSensorException.MSG,
                err_code=AccountIdSensorException.ERR_CODE,
                ex=DuplicateAccountIdException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DuplicateAccountIdException.MSG,
                    err_code=DuplicateAccountIdException.ERR_CODE,
                    var=f"duplicate_account_id: {attribute}"
                )
            )
        )

    
    
