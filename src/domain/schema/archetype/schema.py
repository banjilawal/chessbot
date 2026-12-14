# src/domain/schema/archetype/schema.py

"""
Module: domain.schema.archetype.schema
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from enum import Enum

from config import BoardSetting, GameColor
from domain import Scalar, Schema


class Archetype(Schema, Enum):
    """
    Role:
        -   Metadata

    Responsibilities:
        1.  Static information for defining a Team's constants.

    Attributes:
        rank_row: int
        color: GameColor
        advancing_step: Scalar

    Provides:
        pawn_row: int
        enemy_archetype: Archetype

    Super Class:
        Schema
    """

    def __new__(
            cls,
            color: GameColor,
            rank_row: int,
            advancing_step: Scalar,
    ):
        """
        Args:
            rank_row: int
            color: GameColor
            advancing_step: Scalar
        """
        obj = object.__new__(cls)
        obj._color = color
        obj._rank_row = rank_row
        obj._advancing_step = advancing_step
        return obj
    
    WHITE = (GameColor.WHITE, 0, Scalar(magnitude=1),)
    BLACK = (GameColor.BLACK, (BoardSetting.max_row_index(), Scalar(magnitude=-1),))

    @property
    def color(self) -> GameColor:
        return self._color
    
    @property
    def advancing_step(self) -> Scalar:
        return self._advancing_step
    
    @property
    def rank_row(self) -> int:
        return self._rank_row
    
    @property
    def pawn_row(self) -> int:
        return self._rank_row + self._advancing_step.magnitude
    
    @property
    def enemy_archetype(self) -> Archetype:
        if self is Archetype.WHITE:
            return Archetype(
                GameColor.BLACK, (BoardSetting.max_row_index(), Scalar(magnitude=-1),)
            )
        return Archetype(
            GameColor.WHITE, 0,  Scalar(magnitude=1),
        )

    
    def __str__(self) -> str:
        return (
            f"color:{self._color.name}, "
            f"advancing_step:{self._advancing_step} "
            f"rank_row:{self.rank_row} "
            f"pawn_row:{self.pawn_row}]"
        )