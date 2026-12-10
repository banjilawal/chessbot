# src/artifact/report/trace/encounter/analysis.py

"""
Module: artifact.report.trace.encounter.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import cast

from artifcat import ValidationTraceAnalysis
from domain import CombatantToken, Encounter, Maneuver, Square, Token
from trace import EncounterTrace


class EncounterTraceAnalysis(ValidationTraceAnalysis[Encounter]):
    """
    Role
        -   Data Transfer

    Responsibilities:
        1.  Data from a EncounterValidator forwarded to client validators.

    Attributes:
        id: int
        victim: Token
        location: Square
        attacker_reward: int
        attacker_maneuver: Maneuver
        validation_trace: EncounterTrace

    Provides:
        for_kill_encounter_consumer: bool
        for_checkmate_encounter_consumer: bool
        for_encounter_warning_consumer: bool
        for_stalemate_encounter_consumer: bool

    Super Class:
        ValidationTraceAnalysis
    """
    
    _id: int
    _victim: Token
    _location: Square
    _attacker_reward: int
    _attacker_maneuver: Maneuver
    
    def __init__(
            self,
            id: int,
            victim: Token,
            location: Square,
            attacker_reward: int,
            attacker_maneuver: Maneuver,
            validation_trace: EncounterTrace,
    ):
        """
            id: int
            victim: Token
            location: Square
            attacker_reward: int
            attacker_maneuver: Maneuver
            validation_trace: EncounterTrace
        """
        super().__init__(validation_trace=validation_trace)
        self._id = id
        self._victim = victim
        self._location = location
        self._attacker_reward = attacker_reward
        self._attacker_maneuver =attacker_maneuver
  
    @property
    def id(self) -> int:
        return self._id
    
    @property
    def victim(self) -> Token:
        return self._victim
    
    @property
    def location(self) -> Square:
        return self._location
    
    @property
    def attacker_reward(self) -> int:
        return self._attacker_reward
    
    @property
    def attacker_maneuver(self) -> Maneuver:
        return self._attacker_maneuver
        
    @property
    def validation_trace(self) -> EncounterTrace:
        return cast(EncounterTrace, super().validation_trace)
    
    @property
    def victim_is_combatant(self) -> bool:
        return (
                self._victim is not None and
                isinstance(self._victim, CombatantToken)
        )
    
    @property
    def victim_is_king(self) -> bool:
        return (
                self._victim is not None and
                isinstance(self._victim, KingToken)
        )
    
    @property
    def for_kill_encounter_consumer(self) -> bool:
        return isinstance(self._validation_trace.reference, KillEncounterCarrier)
    
    @property
    def for_checkmate_encounter_consumer(self) -> bool:
        return isinstance(self._validation_trace.reference, CheckmateEncounterCarrier)
    
    @property
    def for_encounter_warning_consumer(self) -> bool:
        return isinstance(self._validation_trace.reference, EncounterWarningCarrier)
    
    @property
    def for_stalemate_encounter_consumer(self) -> bool:
        return isinstance(self._validation_trace.reference, StalemateEncounterCarrier)
    

    