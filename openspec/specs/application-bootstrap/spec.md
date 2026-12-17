# application-bootstrap Specification

## Purpose

Define the operational checks for a new Chess Web development environment.

## Requirements

### Requirement: Process liveness

The application SHALL expose a read-only liveness endpoint independent of database connectivity.

#### Scenario: Check a running process

- **WHEN** a client sends GET /health/
- **THEN** the response status is 200 and the JSON body is {"status":"ok"}

#### Scenario: Reject a write

- **WHEN** a client sends POST /health/
- **THEN** the response status is 405
