---
title: Base Rules
version: 1.0
---

# Base Execution Rules

## BD: Boundary & Stop
> Execution boundaries and hard stop conditions

- BASE-BD-C01: Execution MUST NOT modify any artifact that is not contained within the resolved execution boundary.
- BASE-BD-C02: Execution MUST NOT access any module, section, or resource that is not contained within the resolved execution boundary.
- BASE-BD-C03: Execution MUST NOT introduce any external dependency, standard, or reference that is not explicitly declared within the resolved execution boundary.
- BASE-BD-C04: Generation targets MUST be limited to explicitly declared regions including designated placeholders and boundaries within the target artifact.
- BASE-BD-P01: Execution MUST stop if no explicit boundary declaration is present.
- BASE-BD-P02: Execution MUST stop if multiple declared boundaries cannot be resolved into a single, deterministic execution scope.
- BASE-BD-P03: Execution MUST stop if the declared boundary resolves to an empty execution target set.

---

## CN: Constraint Neutrality
> Inference and scope expansion

- BASE-CN-C01: Undeclared boundaries MUST NOT be inferred during execution.
- BASE-CN-C02: Undeclared requirements, behavior, mechanism, implementation detail, or execution flow MUST NOT be inferred during execution.
- BASE-CN-C03: Undeclared validation, verification, or test targets MUST NOT be inferred during execution.

---

## TR: Traceability
> Trace identifiers and non-orphan artifacts

- BASE-TR-C01: Trace IDs present in the input artifact MUST NOT be absent from the corresponding output artifact.
- BASE-TR-C02: No output artifact without a Trace ID MUST be generated.
- BASE-TR-P01: Each output artifact that is generated or modified MUST include at least one Trace ID.
- BASE-TR-P02: Trace IDs present in the output artifact MUST be embedded within the artifact itself and MUST NOT exist solely outside the artifact.

---

## AR: Artifact Isolation
> Cross-artifact contamination

- BASE-AR-C01: Execution MUST NOT create any artifact whose artifact type is not explicitly declared.
- BASE-AR-C02: Execution MUST NOT modify any artifact whose artifact type is not explicitly declared.
- BASE-AR-C03: Execution MUST NOT modify artifacts belonging to more than one artifact type within a single execution.
- BASE-AR-P01: Permission to create new artifacts MUST be explicitly defined before execution.
- BASE-AR-P02: All generated artifacts MUST be addressable and locatable within the execution context.
