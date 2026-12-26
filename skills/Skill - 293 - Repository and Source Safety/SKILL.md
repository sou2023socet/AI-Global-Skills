---
id: skill-repository-and-source-safety
name: Skill - 293 - Repository and Source Safety
description: Protect repositories and source code by prohibiting Git operations, restricting modifications, analyzing source safety, managing dependency risk, and preserving repository integrity.
---

# Skill - 293 - Repository and Source Safety

## Purpose
Protect repository workspaces and source code by blocking Git operations,
preventing unauthorized modification, reducing dependency risk, and preserving
canonical content and provenance.

## Scope
Owns repository-boundary checks, source-safety review, dependency risk,
modification approval, and integrity findings. It does not execute Git or
overwrite unrelated work.

## Activation
Activate for repository safety, source review, dependency governance, or modification boundaries.
Do not activate for Git operations or prohibited destructive repository actions.

## Required procedure
1. Confirm authorized repository and exact file scope.
2. Refuse Git commands and `.git` metadata access.
3. Inspect source and dependencies read-only.
4. Identify secrets, unsafe commands, untrusted generated code, dependency risk,
   and unexpected changes.
5. Require approval for any modification.
6. Preserve existing work and provenance.
7. Record changed paths, evidence, result, rollback, and residual risk.

## Positive and negative tests
Positive: a source modification is blocked or allowed only within exact scope.
Negative: no `git`, destructive cleanup, secret disclosure, or unrestricted package change occurs.
