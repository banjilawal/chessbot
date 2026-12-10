# src/artifact/report/trace/square/analysis.py

"""
Module: artifact.report.trace.square.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Dict, Optional, cast

from artifcat import SquareTraceAnalysis
from domain import Coord, Formation, SquareState, Token
from trace import SquareTrace
from transit import HomeSquareCarrier


class HomeSquareTraceAnalysis(SquareTraceAnalysis):
    """
    Role
        -   Data Transfer

    Responsibilities:
        1.  Data from a SquareValidator forwarded to client validators.

    Attributes:
        formation: Formation
        validation_trace: SquareTrace

    Provides:
        for_home_square_consumer: bool
        for_public_square_consumer: bool

    Super Class:
        SquareTraceAnalysis
    """


    def __init__(
            self,
            id: int,
            name: str,
            coord: Coord,
            state: SquareState,
            formation: Formation,
            validation_trace: SquareTrace,
            occupant: Optional[Token] | None = None,
    ):
        """
        Args:
            id: int
            name: str
            coord: Coord
            state: SquareState
            formation: Formation
            occupant: Optional[Token]
            validation_trace: SquareTrace
        """
        super().__init__(
            id=id,
            name=name,
            coord=coord,
            state=state,
            occupant=occupant,
            validation_trace=validation_trace,
        )
        self._formation = formation
    
    @property
    def validation_trace(self) -> HomeSquareSquareTrace:
        return cast(HomeSquareTrace, super().validation_trace)
    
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
    def formation(self) -> Formation:
        return self._formation
    
    @property
    def verified_fields(self) -> Dict[str, Any]:
        table = super().verified_fields
        table["formation"] = self._formation
        return table

    

