# src/domain/struct/toggle/orientation/toggle.py

"""
Module: domain.struct.toggle.orientation.toggle
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Dict, Optional, cast

from domain import Toggle
from domain.schema import AxialOrientation, DiagonalOrientation



class OrientationToggle(Toggle):
    """
    Role:
        - Option Selector

    Responsibilities:
        1.  Picks toggle a
                - Coord: Geometric quantity
                - Orientation: Linear Orientation
            as an toggle for product, conversion or simple addition.

    Attributes:
        orientation: Optional[Orientation]
        coord: Optional[Coord]
        entity: Optional[Coord|Orientation]
        is_axial_toggle: bool
        is_orientation_point: bool

    Provides:
        
        - _equal_orientation_points(point: Point) -> bool
        - _equal_axial_toggles(self, point: Point) -> bool
    Super Class:
        Toggle
    """
    _axial: Optional[AxialOrientation]
    _diagonal: Optional[DiagonalOrientation]

    
    def __init__(
            self,
            axial: Optional[AxialOrientation] | None = None,
            diagonal: Optional[DiagonalOrientation] | None = None,
    ):
        """
        Args:
            axial:  Optional[AxialOrientation]
            diagonal: Optional[DiagonalOrientation]
        """
        super().__init__()
        self._axial = axial
        self._diagonal = diagonal
        
    @property
    def entity(self) -> Optional[AxialOrientation| DiagonalOrientation]:
        return self._axial or self._diagonal
    
    @property
    def to_dict(self) -> Dict[str, Any]:
        return {
            "axial": self._axial,
            "diagonal": self._diagonal,
        }
    
    @property
    def is_axial_toggle(self) -> bool:
        return (
                self._diagonal is None and
                self._axial is not None and
                isinstance(self._axial, AxialOrientation)
        )
    
    @property
    def is_diagonal_toggle(self) -> bool:
        return (
                self._diagonal is not None and
                self._axial is None and
                isinstance(self._diagonal, DiagonalOrientation)
        )

    def __eq__(self, other):
        if other is self: return True
        if other is None: return False
        if isinstance(other, OrientationToggle):
            point = cast(OrientationToggle, other)
            if point.is_orientation_point:
                return self._equal_orientation_points(point)
            return self._equal_axial_toggles(self)
        return False
        
    def _equal_orientation_points(self, point: OrientationToggle) -> bool:
        if self.is_orientation_point and point.is_orientation_point:
            return self.entity == point.entity
        return False
    
    def _equal_axial_toggles(self, point: OrientationToggle) -> bool:
        if self.is_axial_toggle and point.is_axial_toggle:
            return self.entity == point.entity
        return False
    
    