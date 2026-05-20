---
title: Source Code Generation Rules
version: 1.0
extends: base.md
---

# Source Code Generation Rules

> This file extends base.md with source code-specific rules.
> All base rules (BD, CN, TR, AR) apply with CODE- prefix.

This rule file applies the base execution rules to source code generation. No additional source-code-specific rules are defined beyond the base rules.

## TI: Test Integrity
> Misuse of test artifacts

- CODE-TI-C01: Test artifacts MUST NOT modify or affect production source code.
- CODE-TI-C02: Test changes MUST NOT expand the validation scope beyond what has been explicitly declared.
- CODE-TI-C03: Tests MUST NOT redefine expected behavior of the production code.
- CODE-TI-C04: Tests MUST NOT infer requirements or expected behavior from the implementation of the production code.
- CODE-TI-P01: Test modifications MUST preserve the original structure and intent of the tests.
