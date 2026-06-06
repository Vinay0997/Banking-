# Customer Identity And KYC Policy

Document owner: Financial Crimes Compliance  
Audience: Branch operations, digital onboarding, contact center, compliance operations  
Status: Synthetic reference document for RAG demonstration

## Purpose

The bank must establish a reasonable belief that it knows the true identity of each customer before opening a covered account. The customer identity program supports fraud prevention, anti-money-laundering controls, sanctions screening, and ongoing customer risk monitoring.

## Minimum Identity Information

For an individual customer, operations must collect:

- Full legal name.
- Date of birth.
- Residential address. A post office box may be stored as mailing address but is not sufficient by itself for residential address.
- Tax identification number or approved alternative for nonresident customers.
- Government identification type, number, issuing jurisdiction, and expiration date when applicable.

For a business customer, operations must collect:

- Legal entity name.
- Tax identification number.
- Registered business address and principal place of business.
- Entity type and formation jurisdiction.
- Beneficial ownership information when required by the account type and risk tier.
- Authorized signers and control person details.

## Verification

Identity verification may use documentary or nondocumentary methods. Documentary verification includes government identification, formation documents, board resolutions, or certified business registrations. Nondocumentary verification includes credit bureau checks, trusted database checks, device intelligence, account history, and out-of-wallet questions.

If verification fails, the employee must not complete onboarding until the exception path is documented. High-risk exceptions require review by Financial Crimes Compliance.

## Customer Risk Rating

Each customer receives an initial risk rating of low, medium, or high. The rating considers customer type, occupation or industry, geography, product use, expected transaction behavior, sanctions exposure, politically exposed person indicators, and adverse media.

High-risk customers require enhanced due diligence before account activation. Enhanced due diligence includes expected activity narrative, source of funds, purpose of account, ownership structure, and periodic review schedule.

## Ongoing Monitoring

Customer profiles must be refreshed when a triggering event occurs. Triggering events include material change in transaction behavior, returned mail, ownership changes, sanctions alerts, suspicious activity alerts, unusual cash activity, or law-enforcement inquiry.

## Escalation Rules

Escalate to Financial Crimes Compliance when:

- Identity cannot be verified through approved methods.
- A sanctions or watchlist alert remains unresolved.
- Beneficial ownership information is missing or inconsistent.
- Customer activity materially conflicts with expected activity.
- Employee suspects fraud, money laundering, or identity manipulation.

## RAG Answering Guidance

The assistant may explain the policy and summarize operational steps. The assistant must not approve account opening, override due diligence, determine whether to file a suspicious activity report, or tell employees to ignore unresolved sanctions alerts. Any high-risk exception must be routed to human compliance review.

