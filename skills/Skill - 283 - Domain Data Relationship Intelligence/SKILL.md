---
id: skill-domain-data-relationship-intelligence
name: Skill - 283 - Domain Data Relationship Intelligence
description: Map domain entities, ownership, cardinality, lifecycle, constraints, retention, and evidence relationships for domain-analysis documentation.
---

# Skill - 283 - Domain Data Relationship Intelligence

## Purpose
Map domain entities and relationships from verified requirements, schemas,
documentation, or inspected data models without asserting backend behavior that
has not been evidenced.

## Scope

Owns entity discovery, ownership, cardinality, keys, constraints, lifecycle,
lineage, retention, and relationship analysis. It does not access private records,
production databases, or sensitive customer data.

## Activation

Activate for domain modeling, requirements analysis, database design, or migration
planning. Do not activate for direct production data access or undocumented
cross-project discovery.

## Required procedure

1. Establish project context, task scope, permissions, and evidence sources.
2. Inventory entities, attributes, identifiers, owners, lifecycles, and trust boundaries.
3. Define cardinality, requiredness, referential rules, uniqueness, and lifecycle constraints.
4. Separate source-of-truth entities from derived views and external references.
5. Map lineage and retention or deletion behavior.
6. Identify relationship ambiguity, cycles, orphan states, and privacy risks.
7. Produce a diagram and traceable entity relationship matrix.
8. Validate with the least-invasive approved evidence.

## Inputs

Required: scope, source artifacts, and authorization. Optional: schemas, seed
data definitions, migration plans, and synthetic fixtures.

## Outputs

Entity and relationship catalog, ER or Mermaid diagram, constraint matrix,
lineage and retention notes, assumptions, and unresolved questions.

## Error handling and recovery

If required evidence or authorization is missing, stop and report the blocker.
Do not inspect or copy private production records. Preserve unresolved
relationships rather than guessing. Coordinate with database and privacy skills.

## Examples

Example: map customer, order, payment, refund, and audit entities using synthetic
records and show which fields are owned by which domain.

## Positive test scenarios
- An entity relationship map distinguishes source-of-truth and derived data.
- Cardinality and ownership conflicts are reported.
- Retention or deletion constraints are linked to evidence.

## Negative test scenarios
- No private production record is queried or copied.
- No undocumented relationship is asserted as fact.
- No sensitive field is included in public output.

## Quality gates
- Every relationship has ownership and cardinality evidence.
- Unknown relationships remain unresolved.
- Privacy and retention boundaries are explicit.

## Dependencies and handoffs
Coordinate with database architecture, requirements, process modeling,
business-rule, and privacy governance skills.
