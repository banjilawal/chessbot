# src/authorization/computation/sequence/diagonal/permitter.py

"""
Module: authorization.computation.sequence.diagonal.permitter
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from abc import ABC
from typing import Any, Generic, TypeVar, cast

from artifcat import DiagonalSequenceDecision
from authorization import SequencePermitter

from bootstrap import DiagonalSequenceAuthorizationLoader
from request import DiagonalSequencePermissionRequest, DiagonalSequenceRequest
from util import LoggingLevelRouter

T = TypeVar("T", bound="DiagonalSequencePermissionRequest")

class DiagonalSequencePermitter(
    SequencePermitter[T], ABC, Generic[T]
):
    """
    Role:
        -   Permission Authorization

    Responsibilities:
        1.  Perform state and consistency checks on a diagonal spanning
            VectorNodeChain computation applicant.

    Attributes:
        loader: DiagonalSequenceAuthorizationLoader[T]

    Provides:
        -   def execute(candidate: Any) -> DiagonalSequenceDecision

    Super Class:
        SequencePermitter
    """
    
    def __init__(self, loader: DiagonalSequenceAuthorizationLoader[T]):
        """
        Args:
            loader: Optional[DiagonalSequenceAuthorizationLoader]
        """
        super().__init__(loader=loader)
    
    @property
    def loader(self) -> DiagonalSequenceAuthorizationLoader:
        return cast(DiagonalSequenceAuthorizationLoader, super().loader)
    
    @LoggingLevelRouter.monitor
    def execute(self, candidate: Any) -> DiagonalSequenceDecision:
        """
        Checks if a DiagonalSequencePermissionRequest can be granted.

        Action:
            1.  Send an exception in the denial if the loader cannot bootstrap
                the process.
            2.  Otherwise, send a DiagonalSequence approval.
        Args:
            candidate: Any
        Returns:
           DiagonalSequenceDecision
        Raises:
            DiagonalSequencePermitterException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # Handle the case where loader does not bootstrap the process.
        bootstrap = self.loader.execute(candidate=candidate)
        if bootstrap.request_is_denied:
            # Send the exception chain in the denial.
            return DiagonalSequenceDecision.denial(
                exception=DiagonalSequencePermitterException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=DiagonalSequencePermitterException.MSG,
                    err_code=DiagonalSequencePermitterException.ERR_CODE,
                    ex=bootstrap.exception,
                )
            )
        # --- Extract the transaction_request for processing. ---#
        permission_request = cast(DiagonalSequencePermissionRequest, bootstrap.permission_request)
        transaction_request = cast(DiagonalSequenceRequest, bootstrap.transaction_request)

        # --- FORWARD_THE_TRANSACTION_APPROVAL ---#
        return DiagonalSequenceDecision.grant(
            transaction_request=transaction_request,
            permission_request=permission_request,
        )
        