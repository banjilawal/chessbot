# src/domain/model/searchable/announcement/checkmate/model.py

"""
Module: domain.model.searchable.announcement.checkmate.model
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain import KingToken, Announcement, Player


class CheckmateAnnouncement(Announcement):
    """
    Role:
        - Model
        - Data Holder

    Responsibilities:
        1.  Details about an announcement.

    Attributes:
        victor: Player

    Provides:
        
    Super Class:
        Announcement
    """
    _victor: Player
    
    def __init__(self, id: int, victor: Player, defeated_king: KingToken):
        """
        Args:
            id: int
            victor: Player
            defeated_king: KingToken
        """
        super().__init__(id=id, king=defeated_king)
        self._victor = victor
        
    @property
    def defeated_king(self) -> KingToken:
        return super().king
    
    @property
    def victor(self) -> Player:
        return self._victor

    def __eq__(self, other) -> bool:
        if other is None:
            return False
        if other == self:
            return True
        if isinstance(other, CheckmateAnnouncement):
            return self.id == other.id
        return False
    


        
        
        
    