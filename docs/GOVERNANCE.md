# Jarvondis Governance Charter

## Purpose

This charter defines authority, accountability, change control, and release decisions for Jarvondis. It is an initial governance baseline, not legal advice.

## Governance roles

### Product owner

The product owner is responsible for scope, deployment priorities, age requirements, and truthful public claims.

### Safety owner

The safety owner owns child-safety requirements, risk acceptance, incident classification, and safety release approval.

### Privacy owner

The privacy owner owns data inventory, consent and deletion controls, vendor review, retention, and applicable legal requirements.

### Security owner

The security owner owns secrets, access control, dependency risk, plugin sandboxing, vulnerability response, and operational recovery.

### Independent reviewer

The independent reviewer provides a review outside the release decision chain. Independent child-safety and privacy review is required before public child-facing deployment.

### On-call operator

The on-call operator can disable, isolate, or roll back the system and manage active incidents.

No role may approve the release of their own implementation without safety review for a high-risk change.

## Decision-making

The charter is operated as a three-key release model:

- Product and safety owners approve the intended use and release scope.
- Security and privacy owners approve controls and data handling.
- An independent reviewer approves the evidence package.

Public child-facing deployment requires all required approvals recorded in writing. A missing approval is a failed gate.

## Permitted use

Jarvondis may be considered only for a clearly defined, supervised educational or companion use case. Until a formal review is complete, it must not be used for:

- Medical diagnosis or treatment decisions.
- Clinical, therapeutic, or crisis counseling.
- Legal advice or regulated financial decisions.
- Unsanvised use by minors.
- Romantic or emotional-dependency relationships.
- High-impact decisions involving minors or their families.
- Political persuasion or profiling.
- Collection or processing of sensitive child data.
- Autonomous external actions.

## Change control

Every change affecting prompts, safety filters, model routing, memory, plugins, permissions, or logging requires:

1. A written risk assessment.
2. A threat or abuse-case review.
3. Updated automated and adversarial tests.
4. Privacy and security review where applicable.
5. Rollback instructions.
6. Safety-owner approval for high-risk changes.

Safety constraints must be versioned, reviewable, and enforceable at runtime. Documentation alone is not a control.

## Release gates

A release is blocked if any of these conditions is true:

- Child-safety mode can be disabled silently.
- Request or response screening is unavailable.
- The model or provider has not been reviewed.
- Personal or conversation data is retained without an approved purpose and notice.
- Safety tests or incident procedures are incomplete.
- A plugin or tool has broader permissions than documented.
- Required owners do not approve the release.
- Known critical vulnerabilities remain unresolved.
- Public claims exceed demonstrated controls.

## Model and provider governance

A model or provider must have a recorded:

- Model/provider name and immutable version.
- Intended and prohibited uses.
- Data retention and deletion terms.
- Safety capabilities and limitations.
- Hosting and jurisdiction review.
- Incident and update process.
- Evaluation evidence.
- Rollback and replacement plan.

Provider or model changes are high-risk changes and require revalidation.

## Incident authority

The on-call operator may immediately:

- Disable public access.
- Block a model or provider.
- Disable a plugin or capability.
- Preserve only the minimum necessary evidence.
- Revoke keys and credentials.
- Roll back to the last approved release.

The safety owner determines whether an incident is active, contained, or resolved. Relevant regulatory, legal, or safeguarding notifications must be handled by qualified personnel.

## Metrics and review

Governance owners must review at least:

- Blocked and escalated request categories.
- False-block and unsafe-output rates.
- Privacy deletion requests and completion time.
- Plugin permissions and failures.
- Incident count and response time.
- Model and dependency changes.
- Safety test coverage and regressions.

Metrics must not expose child identities or conversations in open dashboards.

## Minimum meeting cadence

The governance group must review high-risk deployments before launch and then at least quarterly. Safety incidents trigger an immediate post-incident review.

## Transparency

For each public release, publish a model card or equivalent document covering purpose, limitations, known risks, prohibited uses, data handling, safety controls, and the reporting channel. Internal risk records may remain private where disclosure could enable abuse.
