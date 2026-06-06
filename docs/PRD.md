# Prompt Injection Firewall PRD

## Purpose

Explainable prompt-injection risk scoring and policy decisions.

## Platform Value

Demonstrates layered AI security controls with findings that operators can inspect.

## Users

- AI platform teams defining shared controls.
- Application teams consuming a reusable policy or service.
- Reviewers and operators inspecting decisions.

## Requirements

- Deterministic reference implementation.
- Explainable decisions and inspectable outputs.
- No hosted dependencies in tests.
- CI validates the product contract.

## Non-goals

- Full production identity, storage, or provider integrations.
- A generic all-in-one AI platform.

## Success Criteria

- The core policy produces repeatable decisions.
- Tests cover the highest-risk paths.
- The module can be replaced behind the same contract.
