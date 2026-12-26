# src/transit/dispatcher/attack/space/axial/west/dispatcher/attack.py

"""
Module: transit.dispatcher.attack.space.axial.west.attack
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain.blueprint import WestAxialBlueprint
from transit.dispatcher.transaction.attack import AxialAttack
from err import WestAxialAttackException
from artifcat import AttackResult, MethodResultType
from space import WestAxial
from operation.toolkit import WestAxialAttackToolkit
from util import LoggingLevelRouter


class WestAxialAttack(AxialAttack[WestAxial]):
    """
    Role:
        - Attack
        - Integrity Management

    Responsibilities:
        1.  Create an EastAxial from the origin.

    Attributes:
            attack_toolkit: Optional[WestAxialAttackToolkit]

    Provides:
        -   def execute(origin: Vector) -> AttackResult[EastAxial]

    Super Class:
        AxialAttack
    """
    def __init__(
            self, 
            attack_toolkit: Optional[WestAxialAttackToolkit] | 
                             None = WestAxialAttackToolkit()
    ):
        """
        Args:
            attack_toolkit: Optional[WestAxialAttackToolkit]
        """
        super().__init__(attack_toolkit=attack_toolkit)
    
    @LoggingLevelRouter.monitor
    def execute(
            self,
            blueprint: WestAxialBlueprint
    ) -> AttackResult[WestAxial]:
        """
        Attack a safe WestAxial.

        Action:
            1.  Send an exception chain in the AttackResult if either
                    - The blueprint is flagged unsafe.
                    - The assembler does not return a product.
            2.  Otherwise, cast the assembler product as a WestAxial then,
                send in the success result,
        Args:
            blueprint: WestAxialBlueprint
        Returns:
            AttackResult[WestAxial]
        Raises:
            WestAxialAttackException
        """
        method = f"{self.__class__.__name__}.attack"
        
        # Handle the case where the blueprint is not certified safe.
        validation = self.attack_toolkit.root_certifier.execute(
            candidate=blueprint
        )
        if validation.is_failure:
            # Send the exception chain on failure.
            return AttackResult.failure(
                WestAxialAttackException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=WestAxialAttackException.MSG,
                    err_code=WestAxialAttackException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.ATTACK_RESULT,
                    ex=validation.exception
                )
            )
        # --- Handoff the validated blueprint to the assembler. ---#
        assembly = self.attack_toolkit.assembler.execute(
            blueprint=cast(WestAxialBlueprint, validation.payload)
        )
        # Handle the case where assembler cannot satisfy the product request.
        if assembly.is_failure:
            # Send the exception chain on failure.
            return AttackResult.failure(
                WestAxialAttackException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=WestAxialAttackException.MSG,
                    err_code=WestAxialAttackException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.ATTACK_RESULT,
                    ex=assembly.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        return AttackResult.success(cast(WestAxial, assembly.authorization_applicant))