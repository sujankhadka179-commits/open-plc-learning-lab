# OpenPLC Learning Lab

Free, beginner-friendly learning resources for PLC and industrial automation concepts.

## Project status

**Early-stage educational project.** The repository is being built in public. Examples are educational and must be reviewed and tested on the intended hardware or simulator before use in a real machine.

## Goals

- Explain PLC fundamentals with clear, practical examples.
- Document inputs, outputs, sensors, actuators, and basic control sequences.
- Compare relay logic and PLC-based approaches at a conceptual level.
- Provide safe, reproducible learning exercises for students and junior automation engineers.
- Welcome corrections and contributions from the automation community.

## Planned learning path

1. PLC fundamentals and scan cycle
2. Digital inputs and outputs
3. Sensors and actuators
4. [Start/stop latch (conceptual example)](examples/basic-start-stop-latch/README.md)
5. Interlocks, fault handling, and reset concepts
6. Pick-and-place sequence: requirements and state diagram
7. [S7-1500 VARIANT sensor diagnostics design note](docs/s7-1500-variant-sensor-diagnostics.md)
8. Siemens LOGO! and S7-1200: platform-specific notes (clearly labelled)
9. Testing, simulation, and documentation

## Repository structure

- `docs/` — learning notes and explanations
- `examples/` — small, self-contained educational examples
- `diagrams/` — source files for diagrams
- `CONTRIBUTING.md` — how to contribute
- `SAFETY.md` — safety limitations and review checklist

## Safety

This project is for education only. Do not use examples as the sole basis for controlling real machinery. Real installations require a qualified risk assessment, appropriate safety-rated components and circuits, validation, and review by competent personnel. Emergency-stop and other safety functions must not depend solely on ordinary PLC application logic.

## Contributing

Issues and pull requests are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [SAFETY.md](SAFETY.md) first.

## Licence

Unless a file says otherwise, this project is licensed under the MIT Licence. See [LICENSE](LICENSE).


## Run the educational logic tests

Python 3 is required; the reference model uses only the Python standard library.

```bash
python -m unittest discover -s tests -v
```

These tests verify the repository's educational Python reference model only. They do not test a PLC, electrical circuit, or physical machine.
