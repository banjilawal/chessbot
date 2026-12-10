# src/transit/carrier/model/account/extractor/extractor.py

"""
Module: transit.carrier.model.account.extractor.extractor
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from domain import (
    Account, AccountBlueprint, HumanAccount, HumanAccountBlueprint, MachineAccount,
    MachineAccountBlueprint
)


class AccountBlueprintExtractor:
    
    def execute(self, model: Account) -> AccountBlueprint:
        id = model.id
        
        if isinstance(model, MachineAccount):
            machine_name = model.name
            return MachineAccountBlueprint(
                id=id,
                name=machine_name,
            )
        account = cast(HumanAccount, model)
        return HumanAccountBlueprint(
            id=id,
            firstname=account.firstname,
            lastname=account.lastname,
            email=account.email,
        )
