# S7-1500: Type-independent sensor diagnostics with VARIANT

**Status: design note — not yet implemented or tested in TIA Portal / PLCSIM.**

This note describes an architecture for reusing one diagnostic function block across several numeric sensor data types. It is an original learning summary, not a copied PLC project or a validated machine-control design.

## 1. Why use a generic diagnostic block?

An automation project may store measured values in different PLC types. For example, an unscaled analogue input may be represented as an integer, while a scaled process value may be a floating-point number. Duplicating the same range and signal-quality logic for every type makes later maintenance harder.

For an S7-1500 application, a block can accept a `VARIANT` reference, identify the referenced type at runtime, retrieve it into a matching temporary variable, and convert supported numeric values to one internal calculation type such as `LREAL`. The diagnostic calculations can then be shared.

This is appropriate when a clear, deliberately limited set of input types is defined. A generic interface should not mean accepting every possible type without checking it.

## 2. Siemens instructions involved

- **`TypeOf`** checks the data type referenced by a `VARIANT`. Siemens documents its use in SCL within an `IF` or `CASE` construct.
- **`VariantGet`** reads the referenced value into a destination tag. The destination type must match the type of the referenced value.
- **Explicit conversion** moves each supported value into a common numeric representation for the shared diagnostic calculations.

For an FB interface, Siemens' valid-data-type table lists `VARIANT` for `Input`, `InOut`, and `Temp`; it is not listed for FB `Output` or `Static`. Keep persistent diagnostic state (such as the last accepted sample and timer instance) in suitable static variables, not in the VARIANT parameter itself.

## 3. Suggested block design

A future implementation could use the following interface concept:

| Section | Suggested item | Purpose |
|---|---|---|
| Input | `Sensor : VARIANT` | Reference to the source sensor tag |
| Input | `MinValid : LREAL` | Configured lower engineering or raw-value boundary |
| Input | `MaxValid : LREAL` | Configured upper engineering or raw-value boundary |
| Input | `Deadband : LREAL` | Minimum accumulated change treated as movement |
| Input | `StuckTime : TIME` | Duration with no qualifying movement |
| Output | `Value : LREAL` | Normalized value for display or downstream logic |
| Output | `Status : INT` | Diagnostic result |
| Output | `Fault : BOOL` | Convenience summary of non-normal status |
| Static | Reference sample, timer, initialization state | Per-instance diagnostic memory |
| Temp | Type-specific receive variables and working flags | Runtime type handling |

A reasonable initial whitelist for an educational implementation is `INT`, `DINT`, `REAL`, and `LREAL`. Any additional type, such as `WORD`, should be added deliberately with a defined numeric interpretation and a matching test. A bit-string type must not be silently treated as a signed or unsigned measurement.

## 4. Diagnostic states

The following status convention is one possible project-level choice. It is not a Siemens standard status assignment.

| Status | Meaning |
|---:|---|
| 0 | No diagnostic condition detected |
| 1 | Value below configured lower boundary |
| 2 | Value above configured upper boundary |
| 3 | No movement beyond the configured deadband for the configured time |
| 99 | Referenced data type is not in the supported whitelist |

The `Fault` output can be derived from whether the status is nonzero. If outputs are used by an HMI or alarm system, document priority and reset behaviour explicitly.

## 5. Processing sequence

1. Validate configuration: require a sensible lower/upper range, a non-negative deadband, and a valid monitoring time.
2. Identify the referenced data type using `TypeOf`.
3. For each explicitly supported type, use `VariantGet` with a temporary variable of the exact same type.
4. Convert the received numeric value into `LREAL`.
5. Reject unsupported types and set the documented unsupported-type status.
6. Compare the normalized sample with the configured boundaries.
7. For movement monitoring, compare the sample with a stored reference sample. Update that reference only when the change exceeds the deadband.
8. Accumulate the no-movement time using a timer instance dedicated to this FB instance.
9. Apply a documented status priority, then derive the summary fault output.

## 6. Important engineering limitations

### A stable process value is not automatically a failed sensor

A healthy tank level, pressure, or temperature can remain nearly constant for a long time. A simple no-change timer may therefore report a false stuck-sensor alarm. Enable this diagnostic only when movement is expected, or combine it with operating state, device quality/diagnostic bits, redundant measurement, or process-specific plausibility checks.

### A range alarm does not prove a broken wire

A value outside an engineering range may indicate a sensor fault, an out-of-process condition, scaling error, or configuration problem. An open-wire diagnosis depends on the transmitter, input module, channel configuration, and signal standard. Do not label every under-range value as a broken wire.

### Raw values and engineering values are different

Converting `INT` to `LREAL` changes the representation, not the measurement scaling. Thresholds and deadbands must use the same units as the value being checked. If a raw analogue count is converted to engineering units, document and test the scaling separately.

### Startup and initialization matter

The reference sample needs a defined initialization procedure. On the first valid sample, seed the reference and define whether the stuck timer is inhibited for a startup grace period. Otherwise, startup conditions can create misleading diagnostics.

### Type and configuration checks are part of the design

Test unsupported types, invalid boundaries, negative deadband, invalid timer settings, sensor quality failure, and data changes near the deadband. Review runtime cost on the target CPU if this block is called for many sensors.

### This is not a safety function

Sensor diagnostics are not a substitute for safety-rated systems. Emergency-stop, guard interlocking, safe torque off, and other personnel-protection functions require a project-specific risk assessment, suitable safety-related architecture, validation, and competent review. See [SAFETY.md](../SAFETY.md).

## 7. Test plan before publishing executable SCL

A TIA Portal / PLCSIM test project should cover at least:

- Each supported source type, with positive, negative (where meaningful), and boundary values.
- Each unsupported type and its defined response.
- Values below, at, inside, at the upper boundary, and above configured limits.
- A step change larger than the deadband.
- Small changes that accumulate beyond the deadband.
- A genuinely stable process when movement is not expected.
- A simulated stuck signal when movement is expected.
- First-scan initialization and recovery after a fault.
- Multiple FB instances to confirm their stored samples and timers remain independent.

Record the exact CPU model, firmware, TIA Portal version, simulation environment, and observed results. Until that work is completed, this page remains a design note, not a verified implementation.

## 8. References

- Siemens, [TypeOf: Check data type of a VARIANT or ResolvedSymbol tag (STEP 7 V21.1)](https://docs.tia.siemens.cloud/r/en-us/v21.1/scl-s7-1200-s7-1200-g2-s7-1500/comparator-operations-s7-1200-s7-1200-g2-s7-1500/typeof-check-data-type-of-a-variant-or-resolvedsymbol-tag-s7-1200-s7-1200-g2-s7-1500).
- Siemens, [VariantGet: Read out VARIANT tag value (STEP 7 V21.1)](https://docs.tia.siemens.cloud/r/en-us/v21.1/scl-s7-1200-s7-1200-g2-s7-1500/move-operations-s7-1200-s7-1200-g2-s7-1500/variant-s7-1200-s7-1200-g2-s7-1500/variantget-read-out-variant-tag-value-s7-1200-s7-1200-g2-s7-1500).
- Siemens, [Valid data types in the block interface (STEP 7 V21)](https://docs.tia.siemens.cloud/r/en-us/v21/declaring-the-block-interface/rules-for-declaring-the-block-interface/valid-data-types-in-the-block-interface-s7-1200-s7-1500).
- Further reading: [S7 PLC Tutorial: Data-Type-Independent Sensor Diagnostics](https://instrumentationtools.com/s7-plc-tutorial-data-type-independent-sensor-diagnostics/) by Instrumentation Tools. Consult the original article for its worked example; this repository provides an independently written design summary and review notes.
