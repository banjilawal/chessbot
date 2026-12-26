# src/transit/dispatcher/attack/space/axial/east/dispatcher/attack.py

"""
Module: transit.dispatcher.attack.space.axial.east.attack
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain.blueprint import EastAxialBlueprint
from transit.dispatcher.transaction.attack import AxialAttack
from err import EastAxialAttackException
from artifcat import AttackResult, MethodResultType
from space import EastAxial
from operation.toolkit import EastAxialAttackToolkit
from util import LoggingLevelRouter


class EastAxialAttack(AxialAttack[EastAxial]):
    """
    Role:
        - Attack
        - Integrity Management

    Responsibilities:
        1.  Create an EastAxial from the origin.

    Attributes:
            attack_toolkit: Optional[EastAxialAttackToolkit]

    Provides:
        -   def execute(origin: Vector) -> AttackResult[EastAxial]

    Super Class:
        AxialAttack
    """
    def __init__(
            self, 
            attack_toolkit: Optional[EastAxialAttackToolkit] |  None = None
    ):
        """
        Args:
            attack_toolkit: Optional[EastAxialAttackToolkit]
        """
        super().__init__(attack_toolkit=attack_toolkit or EastAxialAttackToolkit())
    
    @LoggingLevelRouter.monitor
    def execute(
            self,
            blueprint: EastAxialBlueprint
    ) -> AttackResult[EastAxial]:
        """
        Attack a safe EastAxial.

        Action:
            1.  Send an exception chain in the AttackResult if either
                    - The blueprint is flagged unsafe.
                    - The assembler does not return a product.
            2.  Otherwise, cast the assembler product as a EastAxial then,
                send in the success result,
        Args:
            blueprint: EastAxialBlueprint
        Returns:
            AttackResult[EastAxial]
        Raises:
            EastAxialAttackException
        """
        method = f"{self.__class__.__name__}.attack"
        
        # Handle the case where the blueprint is not certified safe.
        validation = self.attack_toolkit.root_certifier.execute(
            candidate=blueprint
        )
        if validation.is_failure:
            # Send the exception chain on failure.
            return AttackResult.failure(
                EastAxialAttackException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EastAxialAttackException.MSG,
                    err_code=EastAxialAttackException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.ATTACK_RESULT,
                    ex=validation.exception
                )
            )
        # --- Handoff the validated blueprint to the assembler. ---#
        assembly = self.attack_toolkit.assembler.execute(
            blueprint=cast(EastAxialBlueprint, validation.payload)
        )
        # Handle the case where assembler cannot satisfy the product request.
        if assembly.is_failure:
            # Send the exception chain on failure.
            return AttackResult.failure(
                EastAxialAttackException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=EastAxialAttackException.MSG,
                    err_code=EastAxialAttackException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.ATTACK_RESULT,
                    ex=assembly.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        return AttackResult.success(cast(EastAxial, assembly.authorization_applicant))