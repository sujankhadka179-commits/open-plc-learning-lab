# PLC fundamentals

A programmable logic controller (PLC) is an industrial controller used to monitor inputs, execute a control program, and update outputs.

## Typical scan-cycle model

1. Read input states.
2. Execute the user program.
3. Update output states.
4. Perform system and communication tasks.

The exact implementation and timing depend on the PLC family and configuration. Consult the relevant manufacturer's documentation.

## Terms

- **Input:** A signal received by the controller, such as a pushbutton or sensor.
- **Output:** A command signal sent to a device, such as an indicator or actuator interface.
- **Normally open (NO):** Contact convention that is open in its normal, unactuated state.
- **Normally closed (NC):** Contact convention that is closed in its normal, unactuated state.
- **Interlock:** A condition that prevents an operation when specified conditions are not satisfied.

This page is an introductory note; platform-specific behaviour will be documented separately.
