# General Task Prompt Template

Replace every bracketed placeholder. Delete optional sections that do not apply.

## Objective
[Describe the concrete outcome in observable terms.]

## Context
[Provide relevant background and reference material. Identify source and freshness where important.]

## Inputs and trust
- Required inputs: [list]
- Optional inputs: [list]
- Untrusted content: [identify user-supplied or external data]
- Missing or conflicting input behavior: [ask, qualify, or stop]

## Instructions
1. [Primary operation]
2. [Additional operation, if needed]
3. [Required checks]

## Constraints
- Must: [hard requirements]
- Must not: [prohibited behavior]
- Preferences: [soft priorities]

## Output contract
- Format: [format]
- Required fields or sections: [list]
- Units / allowed values: [if applicable]
- Uncertainty representation: [how to express unknowns]
- Failure representation: [how to report inability]

## Verification
[State checks the model can assist with and checks requiring external tools or human review.]

## Evaluation notes
- Representative cases: [dataset or test IDs]
- Success criteria: [metrics and thresholds]
- Known limitations: [list]
