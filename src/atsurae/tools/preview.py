"""Get visual previews of the video timeline."""

from atsurae.server import mcp


@mcp.tool()
async def atsurae_preview(
    project_id: str,
    mode: str = "frame",
    time_ms: int | None = None,
    width: int = 640,
    height: int = 360,
    show_guides: bool = False,
    diff_history_id: str | None = None,
) -> str:
    """Get visual preview frames, event points, or before/after diffs.

    Modes:
    - frame: Single frame at a specific timestamp (returns image URL)
    - thumbnail_strip: Series of evenly-spaced thumbnails across the timeline
    - event_points: Key moments (scene changes, audio peaks, transitions)
    - diff: Before/after comparison against a history point

    Previews are generated server-side and returned as temporary URLs.
    Use lower resolution for quick checks, higher for detailed inspection.

    Args:
        project_id: The project to preview.
        mode: Preview mode — "frame", "thumbnail_strip", "event_points", or "diff".
        time_ms: Timestamp for frame mode in milliseconds.
        width: Preview image width in pixels (default: 640).
        height: Preview image height in pixels (default: 360).
        show_guides: Overlay safe area guides and grid (default: False).
        diff_history_id: History entry ID for diff mode comparison.

    Returns:
        JSON string with preview image URL(s) and metadata.
    """
    # TODO: Implement API call to GET /projects/{project_id}/preview
    return f"TODO: Preview project {project_id} in {mode} mode"
