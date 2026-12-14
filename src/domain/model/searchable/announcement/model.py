# src/domain/model/searchable/announcement/announcement.py

"""
Module: domain.model.searchable.announcement.announcement
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional

from domain import KingToken, Square


class Announcement:
    _id: int
    _king: KingToken

    
    def __init__(self, id: int, king: KingToken):
        self._id = id
        self._king = king
        
    @property
    def id(self) -> int:
        return self._id
    
    @property
    def king(self) -> KingToken:
        return self._king
    
    def __eq__(self, other: object) -> bool:
        if other is None:
            return False
        if other is self:
            return True
        if isinstance(other, Announcement):
            return self.id == other.id
        return False
    
    def __hash__(self) -> int:
        return hash(self._id)