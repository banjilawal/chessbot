# src/request/transaction/computation/tree/offset/pawn/category.py

"""
Module: request.transaction.computation.tree.offset.pawn.category
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from enum import Enum, auto


class PawnBasisCategory(Enum):
    OPENING = auto(),
    DEVELOPED = auto(),