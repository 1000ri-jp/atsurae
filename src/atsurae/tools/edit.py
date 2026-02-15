"""Edit clips on the video timeline."""

from atsurae.server import mcp


@mcp.tool()
async def atsurae_edit(
    project_id: str,
    action: str,
    clip_id: str | None = None,
    asset_id: str | None = None,
    layer: int | None = None,
    start_ms: int | None = None,
    end_ms: int | None = None,
    trim_start_ms: int | None = None,
    trim_end_ms: int | None = None,
    position_x: float | None = None,
    position_y: float | None = None,
    scale: float | None = None,
    rotation: float | None = None,
    opacity: float | None = None,
) -> str:
    """Add, move, trim, transform, or delete clips on the timeline.

    Actions:
    - add: Place a new clip from an asset onto a layer at a specific time
    - move: Change a clip's position in time (start_ms) or layer
    - trim: Adjust clip in/out points (trim_start_ms, trim_end_ms)
    - transform: Change position, scale, rotation, or opacity
    - delete: Remove a clip from the timeline

    The timeline uses millisecond precision for all timing values.
    Layers are numbered L1 (background) through L5 (text/telop).

    Args:
        project_id: The project to edit.
        action: Operation — "add", "move", "trim", "transform", or "delete".
        clip_id: Target clip ID (required for move/trim/transform/delete).
        asset_id: Asset to place (required for add).
        layer: Layer number 1-5 (for add or move).
        start_ms: Start time in milliseconds on the timeline.
        end_ms: End time in milliseconds on the timeline.
        trim_start_ms: In-point trim offset from clip start.
        trim_end_ms: Out-point trim offset from clip start.
        position_x: Horizontal position (0.0 = left, 1.0 = right).
        position_y: Vertical position (0.0 = top, 1.0 = bottom).
        scale: Scale factor (1.0 = original size).
        rotation: Rotation in degrees.
        opacity: Opacity (0.0 = transparent, 1.0 = opaque).

    Returns:
        JSON string with the updated clip state.
    """
    # TODO: Implement API call to POST /projects/{project_id}/edit
    return f"TODO: Edit project {project_id}, action={action}"
