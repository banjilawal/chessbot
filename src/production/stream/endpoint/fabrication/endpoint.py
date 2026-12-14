# src/production/stream/endpoint/fabrication/endpoint.py

"""
Module: production.stream.endpoint.fabrication.endpoint
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from domain import Model
from production import ProductionEndpoint

T = TypeVar("T", bound="Model")

class BuildEndpoint(ProductionEndpoint, Generic[T]):
    pass