# src/transit/dispatcher/attack/space/diagonal/southeast/dispatcher/attack.py

"""
Module: transit.dispatcher.attack.space.diagonal.southeast.attack
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain.blueprint import SoutheastDiagonalBlueprint
from transit.dispatcher.transaction.attack import DiagonalAttack
from err import SoutheastDiagonalAttackException
from artifcat import AttackResult, MethodResultType
from space import SoutheastDiagonal
from operation.toolkit import SoutheastDiagonalAttackToolkit
from util import LoggingLevelRouter


class SoutheastDiagonalAttack(DiagonalAttack[SoutheastDiagonal]):
    """
    Role:
        - Attack
        - Integrity Management

    Responsibilities:
        1.  Create an EastAxial from the origin.

    Attributes:
            attack_toolkit: Optional[SoutheastDiagonalAttackToolkit]

    Provides:
        -   def execute(origin: Vector) -> AttackResult[EastAxial]

    Super Class:
        DiagonalAttack
    """
    def __init__(
            self, 
            attack_toolkit: Optional[SoutheastDiagonalAttackToolkit] | 
                             None = SoutheastDiagonalAttackToolkit()
    ):
        """
        Args:
            attack_toolkit: Optional[SoutheastDiagonalAttackToolkit]
        """
        super().__init__(attack_toolkit=attack_toolkit)
    
    @LoggingLevelRouter.monitor
    def execute(
            self,
            blueprint: SoutheastDiagonalBlueprint
    ) -> AttackResult[SoutheastDiagonal]:
        """
        Attack a safe SoutheastDiagonal.

        Action:
            1.  Send an exception chain in the AttackResult if either
                    - The blueprint is flagged unsafe.
                    - The assembler does not return a product.
            2.  Otherwise, cast the assembler product as a SoutheastDiagonal then,
                send in the success result,
        Args:
            blueprint: SoutheastDiagonalBlueprint
        Returns:
            AttackResult[SoutheastDiagonal]
        Raises:
            SoutheastDiagonalAttackException
        """
        method = f"{self.__class__.__name__}.attack"
        
        # Handle the case where the blueprint is not certified safe.
        validation = self.attack_toolkit.root_certifier.execute(
            request=blueprint
        )
        if validation.is_failure:
            # Send the exception chain on failure.
            return AttackResult.failure(
                SoutheastDiagonalAttackException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SoutheastDiagonalAttackException.MSG,
                    err_code=SoutheastDiagonalAttackException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.ATTACK_RESULT,
                    ex=validation.exception
                )
            )
        # --- Handoff the validated blueprint to the assembler. ---#
        assembly = self.attack_toolkit.assembler.execute(
            candidate=cast(SoutheastDiagonalBlueprint, validation.payload)
        )
        # Handle the case where assembler cannot satisfy the product request.
        if assembly.is_failure:
            # Send the exception chain on failure.
            return AttackResult.failure(
                SoutheastDiagonalAttackException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=SoutheastDiagonalAttackException.MSG,
                    err_code=SoutheastDiagonalAttackException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.ATTACK_RESULT,
                    ex=assembly.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        return AttackResult.success(cast(SoutheastDiagonal, assembly.authorization_applicant))