---
title: Source Code Refactoring Rules
version: 1.0
extends: base.md
---

# Source Code Refactoring Rules

> This file extends base.md with refactoring-specific rules.
> All base rules (BD, CN, TR, AR) apply with CODE- prefix.

## ST: Structural Change
> Structural and behavioral integrity

- CODE-ST-C01: Execution MUST NOT perform any structural refactoring unless explicit permission for structural refactoring has been declared.
- CODE-ST-C02: Execution MUST NOT perform structural refactoring and logic changes within the same execution.
- CODE-ST-C03: Execution MUST NOT introduce new functionality unless explicit permission for new functionality has been declared.
- CODE-ST-C04: Execution MUST NOT remove existing behavior unless explicit permission for behavior removal has been declared.
- CODE-ST-C05: Structural elements and constructs in the codebase MUST NOT be repurposed to embed behavior, logic, or decision rules that is outside their designated semantic role.
- CODE-ST-P01: Permission for structural refactoring MUST be explicitly declared before execution.

---

## TI: Test Integrity
> Misuse of test artifacts

- CODE-TI-C01: Test artifacts MUST NOT modify or affect production source code.
- CODE-TI-C02: Test changes MUST NOT expand the validation scope beyond what has been explicitly declared.
- CODE-TI-C03: Tests MUST NOT redefine expected behavior of the production code.
- CODE-TI-C04: Tests MUST NOT infer requirements or expected behavior from the implementation of the production code.
- CODE-TI-P01: Test modifications MUST preserve the original structure and intent of the tests.
