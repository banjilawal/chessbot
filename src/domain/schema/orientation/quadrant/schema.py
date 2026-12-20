# src/domain/schema/orientation/diagonal/schema.py

"""
Module: domain.schema.orientation.diagonal.schema
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from enum import Enum, auto


class DiagonalOrientation(Enum):
    NORTHEAST = auto(),
    NORTHWEST = auto(),
    SOUTHEAST = auto(),
    SOUTHWEST = auto(),

