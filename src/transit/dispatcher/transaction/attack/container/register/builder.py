# src/transit/dispatcher/attack/container/struct/register/dispatcher/attack.py

"""
Module: transit.dispatcher.attack.container.register.attack
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import List, TypeVar

from transit.dispatcher.transaction.attack import ContainerAttackDispatcher
from collection import RegisterSet
from domain.model import TargetVectorSet
from domain.struct.register import VectorRegister
from artifcat import AttackResult
from util import IdFactory, LoggingLevelRouter

T = TypeVar("T", bound="Register")

class RegisterSetAttack(ContainerAttackDispatcher[RegisterSet]):
    
    _target_vector_set: TargetVectorSet
    # _validator: TargetSetValidator
    
    def __init__(
            self,
            target_vector_set: TargetVectorSet,
            # target_set_validator: TargetSetValidator | None = TargetSetValidator(),
    ):
        super().__init__()
        self._target_vector_set = target_vector_set
    #     self._target_set_validator = target_set_validator
    #
    # @property
    # def target_set_validator(self) -> TargetSetValidator[T]:
    #     return self._target_set_validator

    @LoggingLevelRouter.monitor
    def execute(self) -> AttackResult[RegisterSet]:
        method = f"{self.__class__.__name__}.execute"
        
        # # Handle the case where the target_vector_set is not safe to use.
        # validation = target_set_validator.execute(self._target_vector_set)
        # if validation.is_failure:
        #     return AttackResult.failure(
        #         RegisterSetAttackException(
        #             cls_mthd=method,
        #             cls_name=self.__class__.__name__,
        #             msg=RegisterSetAttackException.MSG,
        #             err_code=RegisterSetAttackException.ERR_CODE,
        #             ex=certification.exception,
        #         )
        #
        #     )
        # targets = cast(TargetVectorSet, validation.payload)
        
        registers: List[VectorRegister] = []
        previous = self._target_vector_set.hunter
        
        for target in self._target_vector_set.group.iterator:
            current = target
            register = VectorRegister(
                id=IdFactory.next_id(class_name="VectorRegister"),
                u=previous,
                v=current
            )
            registers.append(register)
            previous = current

        return AttackResult.success(
            RegisterSet(items=tuple(registers))
        )