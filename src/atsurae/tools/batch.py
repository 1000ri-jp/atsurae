"""Execute multiple operations atomically in a single batch."""

from atsurae.server import mcp


@mcp.tool()
async def atsurae_batch(
    project_id: str,
    operations: list[dict],
    atomic: bool = True,
    stop_on_error: bool = True,
) -> str:
    """Execute up to 20 operations atomically in a single call.

    Batch operations are applied in order and can be rolled back as a single
    unit if any operation fails (when atomic=True). This is more efficient
    than making individual tool calls and ensures consistency.

    Each operation in the list is a dict with:
    - tool: The tool name (e.g., "atsurae_edit", "atsurae_audio")
    - params: Dict of parameters to pass to that tool (excluding project_id)

    Example operations list:
    [
        {"tool": "atsurae_edit", "params": {"action": "add", "asset_id": "abc", "layer": 3}},
        {"tool": "atsurae_edit", "params": {"action": "add", "asset_id": "def", "layer": 1}},
        {"tool": "atsurae_audio", "params": {"action": "add", "asset_id": "bgm1"}},
        {"tool": "atsurae_semantic", "params": {"operation": "close_all_gaps"}}
    ]

    Args:
        project_id: The project to modify.
        operations: List of operations (max 20). Each has "tool" and "params" keys.
        atomic: If True, all operations succeed or all are rolled back. Default: True.
        stop_on_error: If True, stop executing on first error. Default: True.

    Returns:
        JSON string with results for each operation and overall status.
    """
    if len(operations) > 20:
        return "Error: Maximum 20 operations per batch."
    # TODO: Implement API call to POST /projects/{project_id}/batch
    return f"TODO: Batch {len(operations)} operations on project {project_id}"
