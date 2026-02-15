"""Inspect project state at different detail levels."""

from atsurae.server import mcp


@mcp.tool()
async def atsurae_inspect(
    project_id: str,
    level: str = "L1",
    include_assets: bool = True,
) -> str:
    """Inspect the current state of a video project.

    Returns project information at three detail levels:
    - L1: Summary — project name, total duration, layer count, track count, asset count
    - L2: Structure — all clips with start/end times, all tracks with types, layer assignments
    - L3: Full detail — complete timeline JSON including all clip properties, transforms,
           audio settings, and rendering parameters

    Use L1 to get a quick overview before making changes.
    Use L2 to understand the timeline structure for precise edits.
    Use L3 when you need the complete state for complex operations.

    Args:
        project_id: The project ID to inspect.
        level: Detail level — "L1" (summary), "L2" (structure), or "L3" (full).
        include_assets: Whether to include asset metadata (uploaded files, generated media).

    Returns:
        JSON string with project state at the requested detail level.
    """
    # TODO: Implement API call to GET /projects/{project_id}?level={level}
    return f"TODO: Inspect project {project_id} at level {level}"
