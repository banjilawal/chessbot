# src/domain/model/searchable/announcement/warning/model.py

"""
Module: domain.model.searchable.announcement.warning.model
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain import KingToken, Announcement, Square, Token


class CheckAnnouncement(Announcement):
    """
    Role:
        - Model
        - Data Holder

    Responsibilities:
        1.  Details about an announcement.

    Attributes:
        id: int
        enemy: Token
        enemy_origin: Square
        danger_zone: Square

    Provides:
        
    Super Class:
        Announcement
    """
    
    _enemy: Token
    _enemy_origin: Square
    _danger_zone: Square



    def __init__(
            self,
            id: int,
            enemy: Token,
            king: KingToken,
            enemy_origin: Square,
            danger_zone: Square,
    ):
        """
        Args:
            id: int
            enemy: Token,
            king: KingToken
            enemy_origin: Square
            danger_zone: Square
        """
        super().__init__(id=id, king=king)
        self._enemy = enemy
        self._enemy_origin = enemy_origin
        self._danger_zone = danger_zone
    
    @property
    def enemy(self) -> Token:
        return self._enemy
    
    @property
    def enemy_origin(self) -> Square:
        return self._enemy_origin
    
    @property
    def danger_zone(self) -> Square:
        return self._danger_zone
    
    @property
    def consistency_exists(self) -> bool:
        return (
            super().consistency_exists and
            self._enemy_origin.occupant == self._enemy and
            self._enemy_origin.coord == self._enemy.footstep.position
        )
    
    @property
    def is_not_consistent(self) -> bool:
        return not self.consistency_exists

    def __eq__(self, other) -> bool:
        if other is None:
            return False
        if other == self:
            return True
        if isinstance(other, CheckAnnouncement):
            return self.id == other.id
        return False
    


        
        
        
    