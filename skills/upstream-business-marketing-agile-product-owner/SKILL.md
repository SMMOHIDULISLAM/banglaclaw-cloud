---
name: "upstream-business-marketing-agile-product-owner"
description: "Agile product ownership toolkit for Senior Product Owner including INVEST-compliant user story generation, sprint planning, backlog management, and velocity tracking. Use for story writing, sprint planning, stakeholder communication, and agile ceremonies."
version: 1.0.0
triggers:
  - "agile product owner"
  - "business marketing agile product owner"
---

<!-- Source: https://github.com/davila7/claude-code-templates/blob/eddb3e287e83e2bf26e9675e9cc7d918b1475003/dashboard/public/component-content/skills/business-marketing/agile-product-owner.json | upstream category: business-marketing | upstream skill: agile-product-owner -->

# Agile Product Owner

Complete toolkit for Product Owners to excel at backlog management and sprint execution.

## Core Capabilities
- INVEST-compliant user story generation
- Automatic acceptance criteria creation
- Sprint capacity planning
- Backlog prioritization
- Velocity tracking and metrics

## Key Scripts

### user_story_generator.py
Generates well-formed user stories with acceptance criteria from epics.

**Usage**:
- Generate stories: `python scripts/user_story_generator.py`
- Plan sprint: `python scripts/user_story_generator.py sprint [capacity]`

**Features**:
- Breaks epics into stories
- INVEST criteria validation
- Automatic point estimation
- Priority assignment
- Sprint planning with capacity
