# src/transit/dispatcher/attack/registry/space/diagonal/dispatcher/attack.py

"""
Module: transit.dispatcher.attack.registry.space.diagonal.attack
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain.blueprint import DiagonalReservoirBlueprint
from transit.dispatcher.transaction.attack import SpaceReservoirAttackDispatcher
from err import DiagonalReservoirAttackException
from surface.topology import DiagonalReservoir
from artifcat import AttackResult, MethodResultType
from operation.toolkit import DiagonalReservoirAttackToolkit
from util import LoggingLevelRouter


class DiagonalReservoirAttack(SpaceReservoirAttackDispatcher[DiagonalReservoir]):
    """
    Role
        - Attack Pipeline
        - Integrity Management
        - Consistency Assurance
        - Workflow Owner

   Responsibilities:
        1.  Ensure a new Diagonal instance is born safe and reliable.

    Attributes:
            attack_toolkit: Optional[DiagonalReservoirAttackToolkit]

    Provides:
        -   def execute(self, blueprint: DiagonalReservoirBlueprint) -> AttackResult[Diagonal]

     Super Class:
         ModelAttack
     """
    
    def __init__(
            self,
            attack_toolkit: Optional[DiagonalReservoirAttackToolkit] |
                             None = DiagonalReservoirAttackToolkit(),
    ):
        """
        Args:
            attack_toolkit: Optional[DiagonalReservoirAttackToolkit]
        """
        super().__init__(attack_toolkit=attack_toolkit)
    
    @property
    def attack_toolkit(self) -> DiagonalReservoirAttackToolkit:
        return cast(DiagonalReservoirAttackToolkit, super().assembler)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: DiagonalReservoirBlueprint) -> AttackResult[DiagonalReservoir]:
        """
        Attack a safe Diagonal.

        Action:
            1.  Send an exception chain in the AttackResult if either
                    - The DiagonalReservoirBlueprint object is flagged unsafe.
                    - The assembler does not return a product.
            2.  Otherwise, cast the assembler product as a Diagonal then, send in the success result,
        Args:
            blueprint: DiagonalReservoirBlueprint
        Returns:
            AttackResult[Diagonal]
        Raises:
            DiagonalReservoirAttackException
        """
        method = f"{self.__class__.__name__}.attack"
        
        # Handle the case where the blueprint is not certified safe.
        validation = self.attack_toolkit.root_certifier.execute(
            request=blueprint
        )
        if validation.is_failure:
            # Send the exception chain on failure.
            return AttackResult.failure(
                DiagonalReservoirAttackException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DiagonalReservoirAttackException.MSG,
                    err_code=DiagonalReservoirAttackException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.ATTACK_RESULT,
                    ex=validation.exception
                )
            )
        # --- Handoff the validated blueprint to the assembler. ---#
        assembly = self.attack_toolkit.assembler.execute(
            candidate=cast(DiagonalReservoirBlueprint, validation.payload)
        )
        # Handle the case where assembler cannot satisfy the product request.
        if assembly.is_failure:
        # Send the exception chain on failure.
            return AttackResult.failure(
                DiagonalReservoirAttackException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DiagonalReservoirAttackException.MSG,
                    err_code=DiagonalReservoirAttackException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.ATTACK_RESULT,
                    ex=assembly.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        return AttackResult.success(cast(DiagonalReservoir, assembly.authorization_applicant))