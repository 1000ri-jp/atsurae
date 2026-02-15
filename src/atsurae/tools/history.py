"""View operation history and rollback changes."""

from atsurae.server import mcp


@mcp.tool()
async def atsurae_history(
    project_id: str,
    action: str = "list",
    history_id: str | None = None,
    limit: int = 20,
) -> str:
    """View operation history and rollback to previous states.

    Actions:
    - list: Show recent operations with timestamps and descriptions
    - detail: Get full details of a specific history entry
    - rollback: Revert the project to the state before a specific operation
    - undo: Undo the most recent operation
    - redo: Redo the most recently undone operation

    Every edit, audio change, semantic operation, and batch is recorded in
    the history. Rollback restores the complete project state (timeline,
    audio, transforms) to the moment before the selected operation.

    Args:
        project_id: The project to inspect history for.
        action: Operation — "list", "detail", "rollback", "undo", or "redo".
        history_id: Specific history entry ID (for detail/rollback).
        limit: Maximum number of history entries to return (for list). Default: 20.

    Returns:
        JSON string with history entries or rollback confirmation.
    """
    # TODO: Implement API call to GET/POST /projects/{project_id}/history
    return f"TODO: History action {action} on project {project_id}"
