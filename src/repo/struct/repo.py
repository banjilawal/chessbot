# src/repo/repo.py

"""
Module: repo.repo
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Generic, TypeVar

from microservice import ChainTrimMicroservice, DeletionMicroservice, InsertionMicroservice, SearchMicroservice
from repo import Repo

T = TypeVar("T", bound="Chain")

class ChainRepo(Repo[T], ABC, Generic[T]):
    """
    Role:
        -   Collection

    Responsibilities:
        1.  Wrapper for DataStructs which provides Insertion and Search services.

    Attributes:
        data: T
        searcher: SearchMicroservice,
        inserter: InsertionMicroservice

    Provides:

    Super Class:
    """
    _trimmer: ChainTrimMicroservice[T]
    _deleter: DeletionMicroservice[T]
    
    def __init__(
            self,
            data: T,
            trimmer: ChainTrimMicroservice[T],
            deleter: DeletionMicroservice[T],
            searcher: SearchMicroservice[T],
            inserter: InsertionMicroservice[T],

    ):
        """
        Args:
            data: T
            searcher: SearchMicroservice,
            inserter: InsertionMicroservice
        """
        super().__init__(data=data, searcher=searcher, inserter=inserter)
        self._trimmer = trimmer
        
        
    