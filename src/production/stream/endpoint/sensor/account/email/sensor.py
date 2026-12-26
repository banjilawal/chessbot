# src/production/stream/endpoint/account/email/sensor.py

"""
Module: production.stream.endpoint.sensor.account.email.sensor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from artifcat import CollisionReport
from collection import AccountStack
from domain import AccountContext
from environment import AccountSensor
from err import AccountEmailSensorException, DuplicateAccountEmailException
from util import LoggingLevelRouter


class AccountEmailSensor(AccountSensor[str]):
    """
    Role:
        -   Sensor

    Responsibilities:
        1.  Detect if an email has already been used.

    Attributes:

    Provides:
        -   def execute(attribute: str, stream: AccountStack) -> CollisionReport

    Super Class:
        AccountSensor
    """

    @LoggingLevelRouter.monitor
    def execute(self, attribute: str, stream: AccountStack) -> CollisionReport:
        """
        Detect if an Account is using the email-address.

        Action:
            1.  Send an exception chain in the report if an Account in the
                stream hits the attribute email.
            2.  Otherwise report no collisions occurred.
        Args:
            attribute: str
            stream: AccountStack
        Result:
            CollisionReport
        Raises:
            AccountEmailSensorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Run the stream ---#
        matches = [
            item for item in stream.human_accounts if (
                    item.email.upper() == attribute.upper()
            )
        ]
        # Handle the case where no particle hits the attribute.
        if len(matches) == 0:
            return CollisionReport.empty()
        # Otherwise report a collision.
        particle = matches[0]
        context = AccountContext(email=attribute)
        return CollisionReport.collision(
            context=context,
            particle=particle,
            exception=AccountEmailSensorException(
                cls_mthd=method,
                cls_name=self.__class__.__name__,
                msg=AccountEmailSensorException.MSG,
                err_code=AccountEmailSensorException.ERR_CODE,
                ex=DuplicateAccountEmailException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DuplicateAccountEmailException.MSG,
                    err_code=DuplicateAccountEmailException.ERR_CODE,
                    var=f"collider_id: {particle.id}, "
                        f"duplicate_email: {attribute}",
                )
            )
        )


    
    
