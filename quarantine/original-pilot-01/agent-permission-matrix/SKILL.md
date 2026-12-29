---
name: agent-permission-matrix
description: "Review the proposed permission mapping of agent tools by user role."
version: 1.0.0
triggers:
  - "agent permission matrix"
  - "এজেন্ট অনুমতি তালিকা"
---

# agent permission matrix

## Required inputs
Roles, tools, actions, sensitivity levels, approval requirements and environment.

## Method
Construct role-action matrix; flag wildcard scopes, ambiguous role inheritance, missing approval and untrusted instructions.

## Output
Least-privilege proposal for owner review.

## Validation
Deny unspecified actions; never modify actual permissions.

## Boundaries
Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.
