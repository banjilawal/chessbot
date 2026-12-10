# src/artifact/report/trace/square/envelope.py

"""
Module: artifact.report.trace.square.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from domain import Coord, Square, SquareState, Token
from production import TraceAnalysis, SquareTrace
from transit import HomeSquareCarrier


class SquareTraceAnalysis(TraceAnalysis[Square]):
    """
    Role
        -   Data Transfer

    Responsibilities:
        1.  Data from a RootSquareValidator forwarded to client validators.

    Attributes:
        id: int
        name: str
        board: Board
        coord: Coord
        state: SquareState
        validation_trace: SquareTrace

    Provides:
        for_home_square_consumer: bool
        for_public_square_consumer: bool

    Super Class:
        Envelope
    """
    _id: int
    _name: str
    _coord: Coord
    _state: SquareState
    _occupant: Optional[Token]

    def __init__(
            self,
            id: int,
            name: str,
            coord: Coord,
            state: SquareState,
            validation_trace: SquareTrace,
            occupant: Optional[Token] | None = None,
            
    ):
        """
        Args:
            id: int
            name: str
            coord: Coord
            state: SquareState
            occupant: Optional[Token]
            validation_trace: SquareTrace
        """
        super().__init__(validation_trace=validation_trace)
        self._id = id
        self._name = name
        self._coord = coord
        self._state = state
        self._occupant = occupant
    
    @property
    def validation_trace(self) -> SquareTrace:
        return cast(SquareTrace, super().validation_trace)
    
    @property
    def id(self) -> int:
        return self._id
    
    @property
    def name(self) -> str:
        return self._name
    
    @property
    def coord(self) -> Coord:
        return self._coord
    
    @property
    def state(self) -> SquareState:
        return self._state
    
    @property
    def occupant(self) -> Optional[Token]:
        return self._occupant
    
    @property
    def for_home_square_consumer(self) -> bool:
        return isinstance(self._validation_trace.reference, HomeSquareCarrier)
    
    @property
    def for_public_square_consumer(self) -> bool:
        return self.for_home_square_consumer
    

