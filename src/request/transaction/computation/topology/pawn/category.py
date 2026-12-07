# src/request/transaction/computation/topology/pawn/category.py

"""
Module: request.transaction.computation.topology.pawn.category
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from enum import Enum, auto


class PawnTopologyCategory(Enum):
    OPENING = auto(),
    DEVELOPED = auto(),