# src/domain/interface/offsetable/interface.py

"""
Module: domain.interface.offsetable.interface
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC


class Offsetable(ABC):
    """
    Role:
        -   Interface

    Responsibility:
        1.  Indicates an entity can travel to a single position a position within the range of a
            delta vector from an origin node.

    Attributes:

    Provides:

    Super Class:
        DomainInterface
    """
    pass