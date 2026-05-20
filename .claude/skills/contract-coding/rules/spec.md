---
title: Specification Generation Rules
version: 1.0
extends: base.md
---

# Specification Generation Rules

> This file extends base.md with specification-specific rules.
> All base rules (BD, CN, TR, AR) apply with SPEC- prefix.

## TR: Traceability (Spec Extensions)
> Trace identifiers and spec chain integrity

- SPEC-TR-C03: A Trace ID in a spec document MUST NOT reference an item that does not exist in the upstream document.
- SPEC-TR-P03: Each output spec document artifact produced by a single execution MUST reference exactly one Trace ID.

---

## ST: Structural Change
> Template structure and section integrity

- SPEC-ST-C01: Spec generation execution MUST NOT perform any modification to the template-defined section structure under any circumstance. The section structure is immutable and defined exclusively by the template.
- SPEC-ST-C02: Execution MUST NOT perform modification of template-defined section structure and logic changes within the same execution.
- SPEC-ST-C03: Execution MUST NOT introduce new sections, requirements, or acceptance criteria not defined in the template unless explicit permission has been declared.
- SPEC-ST-C04: Execution MUST NOT remove template-defined sections or existing requirement items unless explicit permission for behavior removal has been declared.
- SPEC-ST-C05: Each generated item or element in a spec document artifact MUST include all required declarative fields as specified by the template.
- SPEC-ST-C06: Structural elements and fields defined by the template MUST NOT be repurposed to embed behavior, logic, decision rules, or execution flow that is outside their designated semantic role.
