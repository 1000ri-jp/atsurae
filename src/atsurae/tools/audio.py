"""Manage audio tracks, volume, and ducking."""

from atsurae.server import mcp


@mcp.tool()
async def atsurae_audio(
    project_id: str,
    action: str,
    track_id: str | None = None,
    asset_id: str | None = None,
    start_ms: int | None = None,
    end_ms: int | None = None,
    volume_db: float | None = None,
    fade_in_ms: int | None = None,
    fade_out_ms: int | None = None,
    ducking_target_track: str | None = None,
    ducking_amount_db: float | None = None,
    track_type: str | None = None,
) -> str:
    """Manage audio tracks — add, adjust volume, configure ducking.

    Actions:
    - add: Add an audio asset to a track (BGM, narration, SFX)
    - adjust: Change volume, fade in/out for an existing track
    - duck: Configure audio ducking (lower BGM when narration plays)
    - remove: Remove an audio track
    - mute: Mute/unmute a track

    Audio ducking automatically lowers background music volume when narration
    or voice tracks are active, creating professional-sounding mixes.

    Args:
        project_id: The project to modify.
        action: Operation — "add", "adjust", "duck", "remove", or "mute".
        track_id: Target audio track ID (for adjust/duck/remove/mute).
        asset_id: Audio asset to add (for add action).
        start_ms: Start time on the timeline in milliseconds.
        end_ms: End time on the timeline in milliseconds.
        volume_db: Volume adjustment in decibels (0 = original, -6 = half).
        fade_in_ms: Fade in duration in milliseconds.
        fade_out_ms: Fade out duration in milliseconds.
        ducking_target_track: Track ID that triggers ducking (e.g., narration track).
        ducking_amount_db: How much to reduce volume when ducking (e.g., -12).
        track_type: Type of audio track — "bgm", "narration", "sfx", or "voice".

    Returns:
        JSON string with the updated audio track state.
    """
    # TODO: Implement API call to POST /projects/{project_id}/audio
    return f"TODO: Audio action {action} on project {project_id}"
