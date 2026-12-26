# src/transit/dispatcher/fabrication/search/stack/game/dispatcher.py

"""
Module: transit.dispatcher.fabrication.search.stack.game.builder
Author: Banji Lawal
Created: 2026-04-03
version: 0.0.2
"""

from __future__ import annotations


class GameContextBuilder(ContextBuilder[Game]):
    """
     Role:Build, Data Integrity Guarantor, Security.

    Responsibilities:
    1.  Ensure a GameContext instance is certified safe, reliable, and consistent before use.
    2.  If verification fails indicate the reason in an exception, returned to the caller.

    Super Class:
        *   Builder

    # PROVIDES:
        * GameContextBuilder

    
    # INHERITED ATTRIBUTES:
    None
    """
    
    @classmethod
    @LoggingLevelRouter.monitor
    def validate(
            cls,
            candidate: Any,
            agent_service: AgentService = AgentService(),
            identity_service: IdentityService = IdentityService(),
    ) -> BuildResult[Game]:
        """
        # ACTION:
            1.  Confirm that only one in the (id, owner) tuple is not null.
            2.  Certify the not-null attribute is safe using the appropriate entity_service and builder.
            3.  If any check fais return a BuildResult containing the exception raised by the failure.
            4.  On success send the verified GameContext in a BuildResult.

        # PARAMETERS:
        Only one these must be provided:
            *   id (Optional[int])
            *   owner (Optional[Player])

        These Parameters must be provided:
            *   player_service (AgentService)
            *   identity_service (IdentityService)

        # RETURNS:
        BuildResult[Game] containing either:
            - On success: GameContext in the payload.
            - On failure: Exception.

        Raises:
            *   TypeError
            *   NullGameContextException
            *   ZeroGameContextFlagsException
            *   ArenaGameContextFlagsException
            *   InvalidGameContextException
        """
        method = "GameContextBuilder.execute"
        try:
            # Handle the case where the rank does not exist.
            if candidate is None:
                return BuildResult.failure(
                    NullGameContextException(f"{method}: {NullGameContextException.MSG}")
                )
            # Handle the case where the rank is not a GameContext.
            if not isinstance(candidate, GameContext):
                return BuildResult.failure(
                    TypeError(f"{method}: Expected GameContext, got {type(candidate).__name__} instead.")
                )
            # After existence and type checks cast the rank for further processing.
            context = cast(GameContext, priming.authorization_applicant)
            
            # Handle the case where no attribute-value tuple is enabled.
            if len(context.to_dict()) == 0:
                return BuildResult.failure(
                    ZeroGameContextFlagsException(f"{method}: {ZeroGameContextFlagsException.MSG}")
                )
            # Handle the case where more than one attribute-value tuple is enabled.
            if len(context.to_dict()) == 0:
                return BuildResult.failure(
                    ArenaGameContextFlagsException(f"{method}: {ArenaGameContextFlagsException.MSG}")
                )
            # Make sure a search target exists in the map. Cannot perform a search without an
            
            # property-value pair.
            if len(context.to_dict()) == 0:
                return BuildResult.failure(
                    ZeroGameContextFlagsException(f"{method}: {ZeroGameContextFlagsException.MSG}")
                )
            # Return an error if more than one property value pair exists in the map.
            if len(context.to_dict()) > 1:
                return BuildResult.failure(
                    ArenaGameContextFlagsException(
                        f"{method}: {ArenaGameContextFlagsException.MSG}"
                    )
                )
            
            # Build the id GameContext if its flag is enabled.
            if context.id is not None:
                build = identity_service.validate_id(candidate=context.id)
                if build.is_failure:
                    return BuildResult.failure(builder.exception)
                # On build success return the id_game_context in a BuildResult.
                return BuildResult.success(context)
            
            # Verify the id flag if its enabled.
            if context.agent is not None:
                build = agent_service.execute.search_service(request=context.agent)
                if build.is_failure:
                    return BuildResult.failure(builder.exception)
                # On build success return the agent_game_context in a BuildResult.
                return BuildResult.success(context)
            
        # Finally, for unhandled exception, wrap it inside an InvalidGameContextException. Then send the
        # exception-chain in a BuildResult.
        except Exception as ex:
            return BuildResult.failure(
                InvalidGameContextException(
                    ex=ex, msg=f"{method}: {InvalidGameContextException.MSG}"
                )
            )
