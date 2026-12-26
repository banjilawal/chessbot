# src/bootstrap/fabrication/model/vector/loader.py

"""
Module: bootstrap.fabrication.model.vector.loader
Author: Banji Lawal
Created: 2026-03-30
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast

from artifcat import BuildResult
from domain import Vector, VectorBlueprint
from err import VectorBuildLoaderException, VectorBuildRequestNullException
from exchange import VectorBuildRequest, VectorValidationRequest, VectorValidationService
from fabrication import ModelBuildLoader
from util import IdFactory, LoggingLevelRouter


class VectorBuildLoader(ModelBuildLoader[Vector]):
    """
    Role
        -   Authorization
        -   Bootstrap
        
    Responsibilities:
        1.  Initialize the Vector build process by preparing a VectorBlueprint
            if the BuildRequest is correct.

    Attributes:
        validator: VectorValidationServer

    Provides:
        -   def execute(request: VectorBuildRequest) -> BuildResult[VectorBlueprint]

    Super Class:
        BuildLoader
    """
    
    def __init__(
            self,
            validator: Optional[VectorValidationService] | None = None,
    ):
        """
        Args:
            validator: Optional[VectorValidationServer]
        """
        super().__init__(validator=validator or VectorValidationService())
    
    @property
    def validator(self) -> VectorValidationService:
        return cast(VectorValidationService, super().validator)
        
    @LoggingLevelRouter.monitor
    def execute(self, request: VectorBuildRequest) -> BuildResult[VectorBlueprint]:
        """
        Prepare a VectorBlueprint which guarantees a safe Vector.
        
        Action:
            1.  Send an exception chain in the BuildResult if any of the following occur
                    -   The request is null or the wrong type.
                    -   The request does not contain a valid VectorBlueprint.
            2.  Otherwise, forward the safe blueprint.
        Args:
            request: VectorBuildRequest
        Returns:
            BuildResult[VectorBlueprint]
        Raises:
            VectorBuildLoaderException
        """
        method = f"{self.__class__.__name__}.execute"
        
        # --- Verify the request is safe. ---#
        priming = self.priming_validator.execute(
            candidate=request,
            target_model=VectorBuildRequest,
            null_exception=VectorBuildRequestNullException(),
        )
        # Handle the case where the request is flagged.
        if priming.is_failure:
            # Send the exception chain on failure.
            return BuildResult.failure(
                VectorBuildLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorBuildLoaderException.MSG,
                    err_code=VectorBuildLoaderException.ERR_CODE,
                    ex=priming.exception,
                )
            )
        # --- Cast the priming result for additional processing. ---#
        build_request = cast(VectorBuildRequest, priming.authorization_applicant)
        
        # Handle the case where the blueprint is faulty.
        blueprint_validation = self.validator.extract_blueprint(
            request=VectorValidationRequest(
                item=build_request.item,
                id=IdFactory.next_id(class_name="VectorValidationRequest")
            )
        )
        # Send the exception chain on failure.
        if blueprint_validation.is_failure:
            return BuildResult.failure(
                VectorBuildLoaderException(
                    cls_mthd=method,
                    cls_name=self.__class__.__name__,
                    msg=VectorBuildLoaderException.MSG,
                    err_code=VectorBuildLoaderException.ERR_CODE,
                    ex=blueprint_validation.exception
                )
            )
        # --- Forward the work product. ---#
        blueprint = cast(VectorBlueprint, blueprint_validation.payload)
        return BuildResult.success(blueprint)