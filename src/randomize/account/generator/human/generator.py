# src/randomize/account/generator/human/generator.py

"""
Module: randomize.account.generator.human.generator
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations


from typing import Optional

from domain import HumanAccount
from randomize import EmailRandomizer, FirstnameRandomizer, LastnameRandomizer
from util import IdFactory

class HumanAccountGenerator:
    _email_randomizer: EmailRandomizer
    _lastname_randomizer: LastnameRandomizer
    _firstname_randomizer: FirstnameRandomizer
    
    def __init__(
            self,
            email_randomizer: Optional[EmailRandomizer] | None = None,
            lastname_randomizer: Optional[LastnameRandomizer] | None = None,
            firstname_randomizer: Optional[FirstnameRandomizer] | None = None,
    ):
        """
        Args:
            email_randomizer: Optional[EmailRandomizer]
            lastname_randomizer: Optional[LastnameRandomizer]
            firstname_randomizer: Optional[FirstnameRandomizer]
        """
        self._email_randomizer = email_randomizer or EmailRandomizer()
        self._lastname_randomizer = lastname_randomizer or LastnameRandomizer()
        self._firstname_randomizer = firstname_randomizer or FirstnameRandomizer()

        
    
    def execute(self) -> HumanAccount:
        firstname = self._firstname_randomizer.execute()
        lastname = self._lastname_randomizer.execute()
        email = self._email_randomizer.execute(
            firstname=firstname,
            lastname=lastname,
        )
        return HumanAccount(
            firstname=firstname,
            lastname=lastname,
            email=email,
            id=IdFactory.next_id(class_name="Account")
        )
    