## Architecture Overview

This project separates:
- domain models
- business logic
- external dependencies
- delivery (API)

External systems are abstracted behind interfaces to allow:
- deterministic tests
- fault injection
- simulation without infrastructure

The application logic is intentionally simple.
The focus of the project is test strategy, not features.
