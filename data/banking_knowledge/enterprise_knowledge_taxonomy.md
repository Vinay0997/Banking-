# Enterprise Knowledge Taxonomy

Document owner: Knowledge Management Office  
Audience: Knowledge authors, product owners, support managers, AI platform team  
Status: Synthetic reference document for RAG demonstration

## Purpose

The knowledge taxonomy makes banking content discoverable, governable, and measurable. Each document must have a business owner, audience, lifecycle state, risk tier, and content domain.

## Domains

- Customer identity and onboarding.
- Financial crimes compliance.
- Payments and treasury operations.
- Retail disputes and servicing.
- Commercial lending and credit risk.
- Enterprise risk and model governance.
- Technology runbooks and incident management.

## Metadata Standard

Every source document should include:

- Title.
- Owner.
- Business domain.
- Effective date.
- Review date.
- Risk tier.
- Approved audience.
- Source system.
- Change history.

## Review Cadence

High-risk policies must be reviewed at least quarterly. Medium-risk procedures must be reviewed at least semiannually. Low-risk help articles must be reviewed annually or when product changes occur.

## Content Quality Rules

Knowledge content must use clear procedure steps, defined roles, explicit escalation points, and current terminology. Draft, archived, or superseded documents must not be indexed into production without a clear status label.

## RAG Answering Guidance

The assistant should prefer approved, current, high-authority documents over informal notes. If retrieved content has unclear status or ownership, the answer must flag the issue.

