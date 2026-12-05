# src/domain/model/searchable/announcement/stalemate/model.py

"""
Module: domain.model.searchable.announcement.stalemate.model
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


from typing import Optional, cast

from domain import KingToken, Announcement, Maneuver, PlayerBinder, Square, Token


class StalemateAnnouncement(Announcement):
    """
    Role:
        - Model
        - Data Holder

    Responsibilities:
        1.  Details about a StalemateAnnouncement.

    Attributes:
        id: int
        counter_maneuver: Maneuver

    Provides:
        
    Super Class:
        Announcement
    """
    _counter_maneuver: Maneuver

    
    def __init__(
            self,
            id: int,
            attacker_maneuver: Maneuver,
            victim: Maneuver,
            location: Optional[Square] | None = None,
            attacker_reward: Optional[int] | None = None,
    ):
        """
        Args:
            id: int
            attacker_maneuver: Maneuver
            victim: Maneuver
            location: Optional[Square]
            attacker_reward: Optional[int]
        """
        super().__init__(
            id=id,
            victim=victim.traveler,
            attacker_maneuver=attacker_maneuver,
            location=location,
            attacker_reward=attacker_reward,
        )
        
    @property
    def enemies(self) -> PlayerBinder:
        return self.attacker_maneuver.traveler.team.board.arena.player_binder

    def __eq__(self, other) -> bool:
        if other is None:
            return False
        if other == self:
            return True
        if isinstance(other, StalemateAnnouncement):
            return self.id == other.id
        return False
    


        
        
        
    