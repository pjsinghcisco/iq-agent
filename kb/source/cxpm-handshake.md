CXPM to CXE to Delivery Handshake

The most useful way to understand CXPM is not as a standalone org chart, but as the first step in a recurring operating chain:

CXPM defines the offer and requirements -> CX Engineering builds the tooling and platform capability -> theaters or centers deliver the service -> customer outcomes and entitlement data feed back into future portfolio decisions

This handshake is the core mechanism by which strategy becomes executable. Revenue, renewals, margin, and customer outcomes depend on the integrity of that chain.

CXPM-CXE-Delivery chain connection block: CXPM defines all offer requirements for Support Services and Professional Services. Interim leader: Bhaskar Jayakrishnan. Three-part chain: CXPM defines, CXE builds, CX Delivery executes. CXE delivers: Cisco IQ platform and all delivery tooling. Delivery consumers: CX Centers (Buffy Ransom) and theater PS teams (Eric Knipp / Adele Trombetta / Jacqueline Guichelaar). [See cx-engineering.md, cx-org-structure.md, service-portfolio.md]

What CXPM contributes

CXPM defines the customer-facing offer intent: target outcome, scope, packaging logic, commercialization needs, roadmap priority, and where necessary the supporting transactability and entitlement requirements. For executive readers, this is the "what should exist and how should it be sold" layer.

The handoff from CXPM to CX Engineering follows a consistent pattern across offers:

CXPM responsibility	CX Engineering response
Define customer-facing offer and intended outcome	Build enabling delivery application or platform service
Set packaging and commercialization priority	Prioritize engineering scope against roadmap and platform constraints
Identify required workflow, validation, automation, or entitlement experience	Implement toolchain, user experience, data, and runtime capabilities
Shape scale motion for customer and delivery personas	Productize reusable capabilities on Cisco IQ and adjacent platforms
What CX Engineering contributes

CX Engineering turns that intent into working enablement. The engineering-commit material ties Professional Services execution to specific tooling and platform streams, including:

Service as Code (SaC) common tools
Automated Validation Framework (AVF)
IQ Automation Environment (formerly Distributed Automation Environment / DAE)
Method of Procedure (MOP) automation
Migration Automation
Digitized Delivery
Delivery Intelligence
Software Recommendations
Health Checks
Cisco IQ application and platform capabilities

These are not peripheral internal systems. They are the mechanism by which CX can scale delivery, reduce cost, and make offer promises operationally credible.

What delivery contributes

Theaters and centers use those capabilities in real customer work. User-verified facts establish that delivery is split between the three theaters for most Professional Services execution and CX Centers for primarily Support Services plus a portion of shared Professional Services delivery. That means the final leg of the CXPM chain is always grounded in real delivery organizations, not only in product documentation or engineering roadmaps.

The relationship is not only a one-way handoff from CXPM to engineering to delivery. It is a three-part operating loop:

CXPM defines the offer and intended outcome.
CX Engineering builds the enabling tooling and platform surface.
Delivery teams apply those capabilities, generate feedback, and influence the next requirement cycle.
Example 1: Cisco Support
Step 1: PM defines
CXPM defines the support family brand, Cisco Support.
CXPM defines the tier architecture, with the current names Basic, Standard, and Signature, reflecting the April 27, 2026 rename from Cisco Support Standard to Cisco Support Basic and from Cisco Support Enhanced to Cisco Support Standard.
CXPM defines the rename logic and timing.
CXPM defines which features should differentiate the premium tiers.
CXPM defines partner support evolution and partner roadmap sequencing.
CXPM defines the roadmap priorities for on prem, partner, API, and premium capability growth.
Step 2: CXE builds
CX Engineering builds and integrates Cisco IQ support applications.
CXE builds the Connector that enables telemetry, data access, and command execution support.
CXE builds or enables Data Fabric, IAM, AI Framework, AI Assistant, Common Services, and app lifecycle services.
CXE builds support-specific capabilities such as asset integrity, notifications, AI support flows, and premium analytics.
CXE also builds the on prem air-gapped support model required for sensitive customers.
Step 3: Delivery executes
CX Centers, TAC, and partner support channels execute the support motion.
Customers consume tiered entitlements through the platform and through human support teams.
Partners begin consuming partner support experience through planned Early Field Trials.
The result is a combined digital and human support motion.
End-to-end chain
Chain stage	Cisco Support example
PM definition	Tier strategy, naming, entitlement model, premium capability roadmap
CXE build	Cisco IQ, Connector, IAM, AI Assistant, premium support apps, on prem parity
Delivery execution	CX Centers, TAC, partner support, digital self-service, case workflows
Customer outcome	Faster support, more proactive guidance, easier premium upsell path
Example 2: Service as Code (SaC)
Step 1: PM defines
Greg Leider and the CXPM SaC leadership define Service as Code (SaC) as an automation-centric lifecycle offer.
CXPM defines where SaC sits in the portfolio, under Cisco Professional Services Subscription (formerly Lifecycle Services / LCS).
CXPM defines the target use cases, tracks, and market narrative.
CXPM defines what common tools are necessary to make the offer scalable and easier to buy.
CXPM also defines success metrics such as growth in Americas bookings and shorter deal cycles.
Step 2: CXE builds
Engineering leadership under Richard Froom, with named contributors Thomas Dominic and Chandini Goli, builds the enabling toolchain.
CXE builds Common Automation Framework (CAF).
CXE builds the SaC AI Assistant.
CXE builds Network as Code Application Programming Interface (NaC API) capabilities.
CXE integrates these capabilities into Cisco IQ deployment models, including on premise and air-gapped contexts where needed.
CXE adds track support such as ISE as Code, Unified Branch as Code, and SD-WAN support in key tooling.
Step 3: Delivery executes
Theater and center delivery teams use the SaC toolchain to deliver code-driven lifecycle outcomes.
Delivery engineers use automation assets rather than manually rebuilding workflows each time.
Customers receive a more repeatable and scalable automation engagement.
End-to-end chain
Chain stage	SaC example
PM definition	Offer design, Cisco Professional Services Subscription placement, use case prioritization, growth goals
CXE build	CAF, SaC AI Assistant, NaC API, IQ on prem support, track enablement
Delivery execution	Automation-led lifecycle work across architectures
Customer outcome	Faster and more repeatable deployments, lower manual risk, stronger automation adoption
Example 3: Cisco AI Test and Validation (CAIT)
Step 1: PM defines
Radha Shastri, Patrick Pless, and Mac Carr are cited in the product management stream for test and validation requirements.
CXPM defines CAIT as a recurring validation offer.
CXPM places CAIT under Cisco Professional Services Subscription (formerly Lifecycle Services / LCS).
CXPM defines the expected validation outcomes and the customer need for continuous assurance.
Step 2: CXE builds
CXE evolves the validation stack from CX Test Automation Manager (CXTM) toward Automated Validation Framework (AVF).
AVF runs as an application on Cisco IQ.
Engineering work under the Richard Froom context, including Rosilina Varughese, drives that transition.
The platform work includes on prem and air-gapped enablement that matters directly to CAIT use cases.
Step 3: Delivery executes
Delivery engineers across CX Centers and the theater organization use the validation tooling to execute customer engagements.
Delivery is distributed rather than centralized in one model.
In the cited United States example, Wes Moss is called out as delivery leadership context.
Engagement examples from execution material include 50 CX delivery engineers onboarded for field validation and enablement, office hours to handle defects and enhancement requests, and delivery support for named accounts.
End-to-end chain
Chain stage	CAIT example
PM definition	Continuous validation outcome, Cisco Professional Services Subscription packaging, requirement definition
CXE build	CXTM to AVF transition, Cisco IQ runtime, on prem enablement
Delivery execution	Centers and theater-based validation delivery
Customer outcome	Ongoing lifecycle testing and validation, including sensitive deployment contexts
Example 4: Service Validation Services (SVS)
Step 1: PM defines
CXPM defines SVS as a project-based validation offer.
CXPM positions SVS under Cisco Professional Services Transactional (formerly AS-T/PS-T), not under Cisco Professional Services Subscription.
CXPM defines the lab-based validation scope, target outcomes, and technology coverage.
Step 2: CXE builds
CXE provides and evolves the validation tooling, especially AVF and related automation.
CXE ensures the offer can leverage Cisco IQ-aligned validation capabilities over time.
CXE therefore reduces delivery friction and expands validation scale.
Step 3: Delivery executes
Delivery engineers run the engagement in Cisco-provided or customer-aligned lab contexts.
The customer receives a bounded project outcome, not an ongoing subscription relationship.
The offer can still create pull-through into broader validation or lifecycle work later.
End-to-end chain
Chain stage	SVS example
PM definition	Project-based validation scope, Cisco Professional Services Transactional packaging, market positioning
CXE build	AVF and lab-aligned validation tooling
Delivery execution	Lab-based validation engagement
Customer outcome	De-risked production change and faster technology adoption
Canonical example: SVS and CAIT compared

The SVS and CAIT pairing is the clearest side-by-side illustration of the handshake model because both offers share the same engineering toolchain but differ in commercial vehicle and delivery cadence.

Step	SVS / CAIT example
Offer definition	CXPM defines requirements and outcomes for Test and Validation offers, with user-cited product management context including Radha Shastri, Patrick Pless, and Mac Carr
Commercial vehicle	CAIT is transacted through Cisco Professional Services Subscription (formerly Lifecycle Services / LCS); SVS is primarily transacted through Cisco Professional Services Transactional (formerly AS-T/PS-T)
Engineering enablement	CX Engineering builds the tool path from CX Test Automation Manager (CXTM) toward Automated Validation Framework (AVF), with user-cited engineering context including Richard Froom and Rosilina Varughese
Platform runtime	AVF runs as an application on Cisco IQ, available to customer and delivery personas based on entitlement context
Delivery execution	CX delivery engineers in theaters or centers execute the customer engagement; user example cites Wes Moss in United States delivery context

This example prevents a common onboarding mistake: assuming that the customer-visible offer and the enabling system are the same thing. They are not. CXPM owns the offer definition. CX Engineering owns the enabling system. Delivery owns execution.

Cross-example summary
Offer	PM defines	CXE builds	Delivery executes
Cisco Support	Tier structure, premium differentiation, rename logic, roadmap	Cisco IQ support apps, Connector, IAM, AI capabilities	TAC, centers, partners, digital support motion
SaC	Offer design, Cisco Professional Services Subscription packaging, target use cases	CAF, SaC AI Assistant, NaC API, IQ integration	Automation-led lifecycle delivery
CAIT	Recurring validation outcome, Cisco Professional Services Subscription packaging	CXTM to AVF on Cisco IQ, on prem support	Centers and theaters deliver validation engagements
SVS	Transactional validation offer, Cisco Professional Services Transactional packaging	AVF and related lab validation tooling	Project-based validation in lab environments
Executive implication of the handshake

The best indicator of portfolio health is not whether a service name exists. It is whether all three layers align.

If CXPM defines an offer without a build path, the offer stalls.
If engineering builds a tool without clear offer logic, it floats without monetization.
If delivery receives an offer without tooling or entitlement clarity, margin and customer experience suffer.
Without the handshake, CXPM could define offers that are hard to quote, hard to entitle, or expensive to deliver.
Without CXPM, engineering could build impressive internal capabilities that are not aligned to an offer strategy or commercial vehicle.
Without delivery, neither becomes a customer outcome.

CXPM's importance is that it is the function attempting to keep those layers aligned. The execution-commit decks show that Cisco is trying to industrialize this handshake through AI agents, digitized documentation, workflow automation, validation tooling, and common platform services. That is effectively the operating-system layer beneath the CX portfolio.