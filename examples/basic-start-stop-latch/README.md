# Basic start/stop latch (conceptual example)

## Learning objective

Understand how a PLC program can remember a run command after a momentary Start command, and clear that command when the normal Stop circuit is no longer healthy.

This is a vendor-neutral logic exercise. It is not a wiring diagram, a motor starter design, or a safety function.

## Assumptions and signal meanings

| Signal | Meaning when true |
|---|---|
| `StartPressed` | The operator's momentary Start command is active. |
| `StopCircuitHealthy` | The ordinary stop-control input indicates its normal, healthy state. |
| `RunCommand` | The program's internal request to run is active. |

The meaning of `StopCircuitHealthy` is deliberately stated as a logical condition rather than a terminal number or a specific NO/NC wiring instruction. Real input polarity and diagnostics depend on the hardware and design.

## Boolean model

```text
If StopCircuitHealthy is false:
    RunCommand := false
Else if StartPressed is true:
    RunCommand := true
Else:
    retain the previous RunCommand value
```

Equivalent next-state expression:

```text
RunCommand_next = StopCircuitHealthy AND (StartPressed OR RunCommand_previous)
```

The previous value is stored state. In a PLC environment this is typically implemented with an appropriate memory bit or latch instruction, according to the selected platform.

## Expected behaviour

| StopCircuitHealthy | StartPressed | Previous RunCommand | Next RunCommand |
|---|---|---|---|
| false | false | false | false |
| false | true | false | false |
| true | false | false | false |
| true | true | false | true |
| true | false | true | true |
| false | false | true | false |

## Manual test procedure

1. Start with `RunCommand = false`.
2. Set `StopCircuitHealthy = true` and leave `StartPressed = false`. Confirm the command remains false.
3. Set `StartPressed = true` for one test cycle. Confirm the command becomes true.
4. Release Start while keeping the stop-control input healthy. Confirm the command remains true.
5. Set `StopCircuitHealthy = false`. Confirm the command becomes false.
6. Restore the healthy stop-control state without pressing Start. Confirm the command stays false; it must not restart by itself in this model.

Record the simulator or test environment and observed results before describing this example as tested. No physical machinery is required for this exercise.

## Limitations and safety

- `RunCommand` is only a software request. It is not proof that a motor, actuator, or machine is safe to operate.
- This example does not implement emergency-stop, guard monitoring, safe torque off, or any other personnel-protection function.
- Do not use ordinary PLC logic as the sole means of implementing safety functions.
- A real machine requires a project-specific risk assessment, suitable safety-related hardware and architecture, validation, and review by competent personnel.
- Do not connect this teaching example directly to an actuator or use it as a production control design.

## Platform adaptations

A future platform-specific page may show how to express the same state model in a particular PLC environment. It must identify the controller and software version, preserve the signal meanings above, and include tested simulation steps. Do not copy proprietary vendor documentation into this repository.


## Runnable Python reference model

The repository includes a small Python function that implements the same next-state equation. It is an educational reference model only; it does not connect to a PLC or control hardware.

From the repository root, run the standard-library tests:

```bash
python -m unittest discover -s tests -v
```

The six tests cover setting the run command, retaining it after Start is released, clearing it when the stop condition is unhealthy, blocking Start while unhealthy, preventing automatic restart in the model, and rejecting non-boolean inputs.

These tests verify the Python model, not a PLC program or physical machine.
