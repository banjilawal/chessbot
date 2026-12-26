# src/production/stream/endpoint/account/machine/sensor.py

"""
Module: production.stream.endpoint.sensor.account.machine.sensor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from artifcat import CollisionReport
from collection import AccountStack
from domain import AccountContext
from environment import AccountSensor
from err import DuplicateMachineNameException, MachineAccountNameSensorException
from util import LoggingLevelRouter


class MachineAccountNameSensor(AccountSensor[str]):
    """
    Role:
        -   Sensor

    Responsibilities:
        1.  Detect if a name has already been used.

    Attributes:

    Provides:
        -   def execute(attribute: str, stream: AccountStack) -> CollisionReport

    Super Class:
        NameSensor
    """

    @LoggingLevelRouter.monitor
    def execute(self, attribute: str, stream: AccountStack) -> CollisionReport:
        """
        Detect if the name has been assigned to a MachineAccount.

        Action:
            1.  Send an exception chain in the report if an Account in the
                stream hits the attribute name.
            2.  Otherwise, report no collisions occurred.
        Args:
            attribute: str
            stream: AccountStack
        Result:
            CollisionReport
        Raises:
            MachineAccountNameSensorException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Run the stream ---#

        matches = [
            particle for particle in stream.machine_accounts if (
                    particle.name.upper() == attribute.upper()
            )
        ]
        # Handle the case where no particle hits the attribute.
        if len(matches) == 0:
            return CollisionReport.empty()
        # Otherwise report a collision.
        particle = matches[0]
        context = AccountContext(machine_name=attribute)
        return CollisionReport.collision(
            particle=particle,
            context=context,
            exception=MachineAccountNameSensorException(
                cls_mthd=method,
                cls_name=self.__class__.__name__,
                msg=MachineAccountNameSensorException.MSG,
                err_code=MachineAccountNameSensorException.ERR_CODE,
                ex=DuplicateMachineNameException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DuplicateMachineNameException.MSG,
                    err_code=DuplicateMachineNameException.ERR_CODE,
                    var=f"collider_id: {particle.id}, "
                        f"duplicate_machine_name: {attribute}",
                )
            )
        )

    
    
