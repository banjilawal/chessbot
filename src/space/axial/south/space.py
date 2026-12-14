# src/space/axial/south/space.py

"""
Module: space.axial.south.space
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from domain import AxisTerminus, Vector
from space import Axis


class SouthAxis(Axis):
    """
    Role:
        - Data Holder

    Responsibilities:
        1.  Axis bounded between U(x_i, y_i) <= V(x_i, num_rows - 1).

    Attributes:
        origin: Vector
        
    Provides:

    Super Class:
        Axis
    """
    
    def __init__(self, endpoint_a: Vector, ):
        """
        Args:
            endpoint_a: Vector
        """
        super().__init__(
            endpoint_a=endpoint_a,
            endpoint_b=Vector(
                x=0,
                y=AxisTerminus.SOUTH.vector.y
            )
        )
    
    def __eq__(self, other):
        if other is self:
            return True
        if other is None:
            return False
        if isinstance(other, SouthAxis):
            return self.origin == other.origin and self.destination == other.destination
        return False

        
    