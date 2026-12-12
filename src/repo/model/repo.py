# src/repo/model/repo.py

"""
Module: repo.model.repo
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from collection import Stack
from domain import Model
from microservice import InsertionMicroservice, SearchMicroservice
from repo import Repo

T = TypeVar("T", bound="Model")

class ModelRepo(Repo[T], ABC, Generic[T]):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  Wrapper for DataStructs which provides Insertion and Search services.

    Attributes:
        data_struct: Stack[T]

    Provides:

    Super Class:
        Repo
    """
    
    def __init__(
            self,
            data_struct: Stack[T],
            searcher: SearchMicroservice[T],
            inserter: InsertionMicroservice[T],
    ):
        """
        Args:
            data_struct: Stack[T]
            searcher: SearchMicroservice[T]
            inserter: InsertionMicroservice[T]
        """
        super().__init__(data_struct=data_struct, searcher=searcher, inserter=inserter)
        

    