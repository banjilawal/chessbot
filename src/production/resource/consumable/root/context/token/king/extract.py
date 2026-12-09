# src/production/resource/root/context/token/king/resource.py

"""
Module: production.resource.root.context.token.king.resource
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations

from typing import Optional, cast



class KingTokenContextConsumable(TokenContextConsumable[KingTokenContext]):
    """
    Role
        - Data Holder

    Responsibilities:
        1.  Persist ContextBlueprint and ContextCarrier data for KingTokenValidator.

    Attributes:
        contextCarrier: KingTokenContextCarrier
        blueprint: Optional[KingTokenContextBlueprint]

    Provides:

    Super Class:
        TokenContextConsumable
    """

    def __init__(
            self,
            reference: KingTokenContextCarrier,
            blueprint: Optional[KingTokenContextBlueprint] | None = None,
    ):
        """
        Args:
            reference: KingTokenContextCarrier
            blueprint: Optional[KingTokenContextBlueprint]
        """
        super().__init__(reference=reference, blueprint=blueprint)
        
    @property
    def reference(self) -> KingTokenContextCarrier:
        return cast(KingTokenContextCarrier, super().reference)
    
    @property
    def blueprint(self) -> Optional[KingTokenContextBlueprint]:
        return cast(KingTokenContextBlueprint, super().blueprint)