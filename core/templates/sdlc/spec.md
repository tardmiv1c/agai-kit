<!-- Source: AI Software Engineering (book), book.txt lines 6104-6177. Verbatim except book examples -> <placeholders> -->
# TEMPLATE: Feature Specification

<!-- L6104-6177 -->
Recommended lifecycle:
Draft → Review → Approved → Superseded

Status                          Meaning                             How AI should use it
Draft                           written but not approved            may review it; should not
                                                                    implement against it unless
                                                                    explicitly allowed
Review                          being checked for                   may critique it; should not
                                ambiguity, missing criteria         treat it as final
                                and hidden scope
Approved                        accepted by human decision          binding source of truth for
                                                                    the feature
Superseded                      replaced by newer accepted          archive context; do not use
                                spec                                as current instruction

Core rules:
Only Approved spec is binding.
Draft spec is a proposal.
Review spec is not final.
Superseded spec is archive context.

When AI sees several specs:
use the Approved current spec;
ignore Superseded specs unless asked for historical comparison;
ask for clarification if status is missing or contradictory.

This is the approval gate.

A non-developer can create a spec file. This does not make it official automatically.

A human decision makes it official.

9. Minimal feature spec structure
For Chapter 06, use a small practical spec.

Recommended final artifact:
specs/<change-name>.md

Minimal structure:
# Spec — <Change title>

Status: Draft / Review / Approved / Superseded
Owner:
Last updated:

## 1. Purpose

## 2. Users

## 3. Scope

## 4. Non-goals

## 5. Functional requirements

## 6. Non-functional constraints

## 7. Acceptance criteria

## 8. Examples

## 9. Edge cases

## 10. Risks

## 11. Open questions

## 12. Review checklist

## 13. Change log
