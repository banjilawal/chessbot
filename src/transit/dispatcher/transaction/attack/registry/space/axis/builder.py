# src/transit/dispatcher/attack/registry/space/axial/dispatcher/attack.py

"""
Module: transit.dispatcher.attack.registry.space.axial.attack
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain.blueprint import AxialReservoirBlueprint
from transit.dispatcher.transaction.attack import SpaceReservoirAttackDispatcher
from err import AxialReservoirAttackException
from surface.topology import AxialReservoir
from artifcat import AttackResult, MethodResultType
from operation.toolkit import AxialReservoirAttackToolkit
from util import LoggingLevelRouter


class AxialReservoirAttack(SpaceReservoirAttackDispatcher[AxialReservoir]):
    """
    Role
        - Attack Pipeline
        - Integrity Management
        - Consistency Assurance
        - Workflow Owner

   Responsibilities:
        1.  Ensure a new Axial instance is born safe and reliable.

    Attributes:
            attack_toolkit: Optional[AxialReservoirAttackToolkit]

    Provides:
        -   def execute(self, blueprint: AxialReservoirBlueprint) -> AttackResult[Axial]

     Super Class:
         ModelAttack
     """
    
    def __init__(
            self,
            attack_toolkit: Optional[AxialReservoirAttackToolkit] |
                             None = AxialReservoirAttackToolkit(),
    ):
        """
        Args:
            attack_toolkit: Optional[AxialReservoirAttackToolkit]
        """
        super().__init__(attack_toolkit=attack_toolkit)
    
    @property
    def attack_toolkit(self) -> AxialReservoirAttackToolkit:
        return cast(AxialReservoirAttackToolkit, super().assembler)
    
    
    @LoggingLevelRouter.monitor
    def execute(self, blueprint: AxialReservoirBlueprint) -> AttackResult[AxialReservoir]:
        """
        Attack a safe Axial.

        Action:
            1.  Send an exception chain in the AttackResult if either
                    - The AxialReservoirBlueprint object is flagged unsafe.
                    - The assembler does not return a product.
            2.  Otherwise, cast the assembler product as a Axial then, send in the success result,
        Args:
            blueprint: AxialReservoirBlueprint
        Returns:
            AttackResult[Axial]
        Raises:
            AxialReservoirAttackException
        """
        method = f"{self.__class__.__name__}.attack"
        
        # Handle the case where the blueprint is not certified safe.
        validation = self.attack_toolkit.root_certifier.execute(
            request=blueprint
        )
        if validation.is_failure:
            # Send the exception chain on failure.
            return AttackResult.failure(
                AxialReservoirAttackException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxialReservoirAttackException.MSG,
                    err_code=AxialReservoirAttackException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.ATTACK_RESULT,
                    ex=validation.exception
                )
            )
        # --- Handoff the validated blueprint to the assembler. ---#
        assembly = self.attack_toolkit.assembler.execute(
            candidate=cast(AxialReservoirBlueprint, validation.payload)
        )
        # Handle the case where assembler cannot satisfy the product request.
        if assembly.is_failure:
        # Send the exception chain on failure.
            return AttackResult.failure(
                AxialReservoirAttackException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxialReservoirAttackException.MSG,
                    err_code=AxialReservoirAttackException.ERR_CODE,
                    mthd_rslt_type=MethodResultType.ATTACK_RESULT,
                    ex=assembly.exception
                )
            )
        # --- Forward the work product to the caller. ---#
        return AttackResult.success(cast(AxialReservoir, assembly.authorization_applicant))