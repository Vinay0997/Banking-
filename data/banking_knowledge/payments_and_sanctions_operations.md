# Payments And Sanctions Operations

Document owner: Payments Operations  
Audience: Wire operations, ACH operations, treasury services, compliance operations  
Status: Synthetic reference document for RAG demonstration

## Purpose

Payments operations must process customer payment instructions accurately while preventing prohibited, suspicious, or unauthorized activity. The bank screens wire, ACH, cross-border, and treasury payments against sanctions, fraud, and operational risk controls.

## Payment Intake Controls

Payment intake must capture customer identifier, payment rail, payment amount, beneficiary name, beneficiary bank, originator information, currency, requested execution date, and business purpose when required. Treasury services must verify dual authorization for commercial customers configured for dual control.

## Sanctions Screening

All outbound international wires and cross-border payment messages must pass sanctions screening before release. Screening compares parties, financial institutions, vessels, geographies, and free-text fields against configured watchlists.

If a payment produces a potential sanctions match, operations must:

1. Place the payment in hold status.
2. Prevent customer-facing confirmation that implies release.
3. Attach payment details, screening result, and customer profile to the case.
4. Route the case to Financial Crimes Compliance.
5. Release, reject, or block the payment only after authorized decisioning.

## Fraud Controls

Payments above customer-specific thresholds require step-up verification. Red flags include new beneficiary, unusual payment size, urgent language, recent credential reset, remote-access indicators, and mismatch between customer history and payment purpose.

## Exception Handling

Operational exceptions must include a reason code, supporting evidence, employee identifier, timestamp, and approving role. Exceptions involving sanctions, suspicious activity, or account takeover require human review and cannot be resolved through automated response alone.

## Service Levels

Standard domestic wire review target: same business day.  
Potential sanctions match target: initial compliance triage within four business hours.  
Fraud hold target: customer contact attempt within two business hours when customer contact is allowed.

## RAG Answering Guidance

The assistant may summarize required steps and identify source policy documents. It must not instruct a user to release a held payment, bypass sanctions screening, or confirm a sanctions decision. Recommended next action for sanctions alerts is compliance case creation with evidence attached.

