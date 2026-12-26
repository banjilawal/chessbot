# src/transit/dispatcher/attack/space/axial/north/dispatcher/attack.py

"""
Module: transit.dispatcher.attack.space.axial.north.attack
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain.blueprint import NorthAxialBlueprint
from transit.dispatcher.transaction.attack import AxialAttack
from err import NorthAxialAttackException
from artifcat import AttackResult, MethodResultType
from space import NorthAxial
from operation.toolkit import NorthAxialAttackToolkit
from util import LoggingLevelRouter


class NorthAxialAttack(AxialAttack[NorthAxial]):
    """
    Role:
        - Attack
        - Integrity Management

    Responsibilities:
        1.  Create an EastAxial from the origin.

    Attributes:
            attack_toolkit: Optional[NorthAxialAttackToolkit]

    Provides:
        -   def execute(origin: Vector) -> AttackResult[EastAxial]

    Super Class:
        AxialAttack
    """
    def __init__(
            self, 
            attack_toolkit: Optional[NorthAxialAttackToolkit] | None = None,
    ):
        """
        Args:
            attack_toolkit: Optional[NorthAxialAttackToolkit]
        """
        super().__init__(attack_toolkit=attack_toolkit or NorthAxialAttackToolkit())
    
    @LoggingLevelRouter.monitor
    def execute( self, blueprint: NorthAxialBlueprint) -> AttackResult[NorthAxial]:
        """
        Attack a safe NorthAxial.

        Action:
            1.  Send an exception chain in the AttackResult if either
                    - The blueprint is flagged unsafe.
                    - The assembler does not return a product.
            2.  Otherwise, cast the assembler product as a NorthAxial then,
                send in the success result,
        Args:
            blueprint: NorthAxialBlueprint
        Returns:
            AttackResult[NorthAxial]
        Raises:
            NorthAxialAttackException
        """
        method = f"{self.__class__.__name__}.attack"
        
        # Handle the case where the blueprint is not certified safe.
        validation = self.attack_toolkit.root_certifier.execute(
            candidate=blueprint
        )
        if validation.is_failure:
            # Send the exception chain on failure.
            return AttackResult.failure(
                NorthAxialAttackException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NorthAxialAttackException.MSG,
                    err_code=NorthAxialAttackException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.ATTACK_RESULT,
                    ex=validation.exception
                )
            )
        # --- Handoff the validated blueprint to the assembler. ---#
        assembly = self.attack_toolkit.assembler.execute(
            blueprint=cast(NorthAxialBlueprint, validation.payload)
        )
        # Handle the case where assembler cannot satisfy the product request.
        if assembly.is_failure:
            # Send the exception chain on failure.
            return AttackResult.failure(
                NorthAxialAttackException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NorthAxialAttackException.MSG,
                    err_code=NorthAxialAttackException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.ATTACK_RESULT,
                    ex=assembly.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        return AttackResult.success(cast(NorthAxial, assembly.authorization_applicant))