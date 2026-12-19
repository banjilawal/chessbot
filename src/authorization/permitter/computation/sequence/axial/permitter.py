# src/authorization/permitter/computation/sequence/axial/permitter.py

"""
Module: authorization.permitter.computation.sequence.axial.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar, cast

from artifcat import AxialSequenceDecision
from authorization import SequencePermitter

from bootstrap import AxialSequenceAuthorizationLoader
from request import AxialSequencePermissionRequest, AxialSequenceRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="AxialSequencePermissionRequest")

class AxialSequencePermitter(
    SequencePermitter[T], ABC, Generic[T]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Issue a sequenceDecision about a SequencePermissionRequest then forward
            that sequenceDecision to a SequenceWorker.

    Attributes:
        loader: AxialSequenceAuthorizationLoader[T]

    Provides:
        -   def execute(candidate: Any) -> AxialSequenceDecision

    Super Class:
        SequencePermitter
    """
    
    def __init__(self, loader: AxialSequenceAuthorizationLoader[T]):
        """
        Args:
            loader: Optional[AxialSequenceAuthorizationLoader]
        """
        super().__init__(loader=loader)
    
    @property
    def loader(self) -> AxialSequenceAuthorizationLoader:
        return cast(AxialSequenceAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> AxialSequenceDecision:
        """
        Checks if a AxialSequencePermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a AxialSequence approval.
        Args:
            candidate: Any
        Returns:
           AxialSequenceDecision
        Raises:
            AxialSequencePermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case that loader does not bootstrap the process.
        bootstrap = self.loader.execute(candidate=candidate)
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return AxialSequenceDecision.denial(
                exception=AxialSequencePermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=AxialSequencePermitterException.MSG,
                    err_code=AxialSequencePermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Extract the transaction_request for processing. ---#
        permission_request = cast(AxialSequencePermissionRequest, bootstrap.permission_request)
        transaction_request = cast(AxialSequenceRequest, bootstrap.transaction_request)

        # --- Forward the approval. ---#
        return AxialSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        