# src/err/bootstrap/validation/exception.py

"""
Module: err.bootstrap.validation.exception
Author: Banji Lawal
Created: 2026-04-04
version: 0.0.2
"""

from __future__ import annotations

from typing import Any, Optional

from err import LoaderException
from artifcat import MethodResultType

__all__ = [
    # ======================# BLUEPRINT_VALIDATION_LOADER_FAILURE #======================#
    "ValidationLoaderException",
]

# ======================# BLUEPRINT_VALIDATION_LOADER_FAILURE #======================#
class ValidationLoaderException(LoaderException):
    """
    Role:
        - Failure Tracing

    Responsibilities:
        1.  Indicating a Loader failed.

    Attributes:
        msg: str
        err_code: str
        var: Optional[str]
        val: Optional[Any]
        cls_name: Optional[str]
        cls_mthd: Optional[str]
        ex: Optional[Exception]
        mthd_rslt_type: Optional[MethodResultType]
            
    Provides:

    Super Class:
        LoaderException
    """
    MSG = "Loader failed."
    ERR_CODE = "BLUEPRINT_VALIDATION_LOADER_FAILURE"
    MTHD_RSLT_TYPE = MethodResultType.VALIDATION_RESULT
    
    def __init__(
            self,
            msg: str = MSG,
            err_code: str = ERR_CODE,
            var: Optional[str] | None = None,
            val: Optional[Any] | None = None,
            cls_name: Optional[str] | None = None,
            cls_mthd: Optional[str] | None = None,
            ex: Optional[Exception] | None = None,
            mthd_rslt_type: Optional[MethodResultType] | None = None,
    ):
        """
            Args:
            msg: str
            err_code: str
            var: Optional[str]
            val: Optional[Any]
            cls_name: Optional[str]
            cls_mthd: Optional[str]
            ex: Optional[Exception]
            mthd_rslt_type: Optional[MethodResultType]
        """
        msg = msg or self.MSG
        mthd_rslt_type = mthd_rslt_type or self.MTHD_RSLT_TYPE
        err_code = err_code or self.ERR_CODE
        mthd_rslt_type = mthd_rslt_type or self.MTHD_RSLT_TYPE
        super().__init__(
            ex=ex,
            msg=msg,
            var=var,
            val=val,
            err_code=err_code,
            cls_name=cls_name,
            cls_mthd=cls_mthd,
            mthd_rslt_type=mthd_rslt_type,
        )