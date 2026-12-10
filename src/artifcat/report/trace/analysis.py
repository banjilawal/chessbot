# src/artifact/report/trace/envelop.py

"""
Module: artifact.report.trace.analysis
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC, abstractclassmethod, abstractmethod
from typing import Any, Dict, Generic, TypeVar

from artifcat import Report
from domain import Model
from trace import ValidationTrace

T = TypeVar("T", bound="Model")

class ValidationTraceAnalysis(Report, ABC, Generic[T]):
    """
    Role
        -   Reporting

    Responsibilities:
        1.  Transient object which holds intermediate data refined during a multistage
            validation process.
            
    Attributes:
        validation_trace: ValidationTrace[T]

    Provides:

    Super Class:
        Report
    """
    _validation_trace: ValidationTrace[T]
    
    def __init__(self, validation_trace: ValidationTrace[T]):
        """
        Args:
             validation_trace: ValidationTrace[T]
        """
        self._validation_trace = validation_trace
        
    @property
    def validation_trace(self) -> ValidationTrace[T]:
        return self._validation_trace
    
    @property
    @abstractmethod
    def verified_fields(self) -> Dict[str, Any]:
        pass
        
        
    

    