# src/production/resource/consumable/resource.py

"""
Module: production.resource.consumable.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

T = TypeVar("T")

class AbstractResource(ABC, Generic[T]):
    """
    Role
        -   Production Consumable Carrier
        
    Responsibilities:
        1.  A resource which is refined during production then transformed to
            a final product at an endpoint.
 
    Attributes:

    Provides:

    Super Class:
    """


    
