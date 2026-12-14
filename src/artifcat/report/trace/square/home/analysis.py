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
        verified_fields: Dict[str, Any]
        validation_trace: SquareTrace

    Provides:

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
    def verified_fields(self) -> Dict[str, Any]:
        table = super().verified_fields
        table["formation"] = self._formation
        return table

    

