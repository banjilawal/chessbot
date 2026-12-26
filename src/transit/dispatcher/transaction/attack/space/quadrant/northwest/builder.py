# src/transit/dispatcher/attack/space/diagonal/northwest/dispatcher/attack.py

"""
Module: transit.dispatcher.attack.space.diagonal.northwest.attack
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain.blueprint import NorthwestDiagonalBlueprint
from transit.dispatcher.transaction.attack import DiagonalAttack
from err import NorthwestDiagonalAttackException
from artifcat import AttackResult, MethodResultType
from space import NorthwestDiagonal
from operation.toolkit import NorthwestDiagonalAttackToolkit
from util import LoggingLevelRouter


class NorthwestDiagonalAttack(DiagonalAttack[NorthwestDiagonal]):
    """
    Role:
        - Attack
        - Integrity Management

    Responsibilities:
        1.  Create an EastAxial from the origin.

    Attributes:
            attack_toolkit: Optional[NorthwestDiagonalAttackToolkit]

    Provides:
        -   def execute(origin: Vector) -> AttackResult[EastAxial]

    Super Class:
        DiagonalAttack
    """
    def __init__(
            self, 
            attack_toolkit: Optional[NorthwestDiagonalAttackToolkit] | 
                             None = NorthwestDiagonalAttackToolkit()
    ):
        """
        Args:
            attack_toolkit: Optional[NorthwestDiagonalAttackToolkit]
        """
        super().__init__(attack_toolkit=attack_toolkit)
    
    @LoggingLevelRouter.monitor
    def execute(
            self,
            blueprint: NorthwestDiagonalBlueprint
    ) -> AttackResult[NorthwestDiagonal]:
        """
        Attack a safe NorthwestDiagonal.

        Action:
            1.  Send an exception chain in the AttackResult if either
                    - The blueprint is flagged unsafe.
                    - The assembler does not return a product.
            2.  Otherwise, cast the assembler product as a NorthwestDiagonal then,
                send in the success result,
        Args:
            blueprint: NorthwestDiagonalBlueprint
        Returns:
            AttackResult[NorthwestDiagonal]
        Raises:
            NorthwestDiagonalAttackException
        """
        method = f"{self.__class__.__name__}.attack"
        
        # Handle the case where the blueprint is not certified safe.
        validation = self.attack_toolkit.root_certifier.execute(
            request=blueprint
        )
        if validation.is_failure:
            # Send the exception chain on failure.
            return AttackResult.failure(
                NorthwestDiagonalAttackException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NorthwestDiagonalAttackException.MSG,
                    err_code=NorthwestDiagonalAttackException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.ATTACK_RESULT,
                    ex=validation.exception
                )
            )
        # --- Handoff the validated blueprint to the assembler. ---#
        assembly = self.attack_toolkit.assembler.execute(
            candidate=cast(NorthwestDiagonalBlueprint, validation.payload)
        )
        # Handle the case where assembler cannot satisfy the product request.
        if assembly.is_failure:
            # Send the exception chain on failure.
            return AttackResult.failure(
                NorthwestDiagonalAttackException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=NorthwestDiagonalAttackException.MSG,
                    err_code=NorthwestDiagonalAttackException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.ATTACK_RESULT,
                    ex=assembly.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        return AttackResult.success(cast(NorthwestDiagonal, assembly.authorization_applicant))