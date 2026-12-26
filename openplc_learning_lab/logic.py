"""Small, vendor-neutral logic models for learning and simulation.

These functions model control logic only. They are not safety functions and
must not be used as machine-control designs without qualified engineering.
"""


def next_run_command(
    stop_circuit_healthy: bool,
    start_pressed: bool,
    previous_run_command: bool,
) -> bool:
    """Return the next state of a basic start/stop latch.

    If the ordinary stop-control input is not healthy, the run command clears.
    Otherwise, a Start command sets it; in the absence of Start, the previous
    state is retained.

    This is an educational state model, not an emergency-stop or other
    personnel-protection function.
    """
    values = {
        "stop_circuit_healthy": stop_circuit_healthy,
        "start_pressed": start_pressed,
        "previous_run_command": previous_run_command,
    }
    for name, value in values.items():
        if not isinstance(value, bool):
            raise TypeError(f"{name} must be bool, got {type(value).__name__}")

    return stop_circuit_healthy and (start_pressed or previous_run_command)
