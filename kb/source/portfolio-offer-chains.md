Offer Examples and Transaction Chains

The portfolio becomes concrete when viewed through specific offer examples. The corpus provides two canonical patterns: a Test and Validation chain centered on Solution Validation Services (SVS) and Continuous Automation and Integration Testing (CAIT), and an automation-delivery chain centered on Service as Code (SaC). Deeper per-offer treatment of Automated Fault Management (AFM) and other Professional Services constructs follows in dedicated subsections below.

Canonical Test and Validation chain

The user-provided canonical mapping for SVS and CAIT is the clearest example of how CX expects readers to connect offer, vehicle, org ownership, tooling, and platform runtime.

Step	CAIT example	SVS example
Offer	Continuous Automation and Integration Testing (CAIT)	Solution Validation Services (SVS)
Vehicle	Cisco Professional Services Subscription (formerly Lifecycle Services (LCS))	Cisco Professional Services Transactional (formerly PS-T or AS-T)
CXPM requirements owners	Radha Shastri, Patrick Pless, Mac Carr	Radha Shastri, Patrick Pless, Mac Carr
CX Engineering tooling path	CX Test Automation Manager (CXTM) moving toward Automated Validation Framework (AVF)	CX Test Automation Manager (CXTM) moving toward Automated Validation Framework (AVF)
Runtime	Cisco IQ application consumption based on entitlement	Cisco IQ application consumption based on entitlement
Delivery execution	CX Centers and theater delivery participation	CX Centers and theater delivery participation

Expressed as a full chain:

Offer -> Commercial Vehicle -> CXPM requirements -> CX Engineering tooling -> Cisco IQ runtime -> CX delivery execution

SVS in practice: SVS simulates a customer's network environment in a Cisco-provided, Cisco Splunk-monitored lab to validate new technologies, applications, and infrastructure changes before production deployment. Test lifecycle coverage includes design validation, performance and scalability, high availability, resiliency, interoperability, software certification, migration validation, and third-party compatibility. SVS uses AVF alongside Spirent traffic generators and impairment generation tools. The service also applies agentic AI-enriched as-code methodologies. Customer-facing material cites a 40 to 80 percent cost reduction compared with in-house validation as the key business case, reflecting that a major network outage can cost more than $500,000 per hour and that customers cannot sustain in-house validation at the required pace.

Q4 FY26 planning material states that AVF is intended to replace a fragmented tool set, unify the validation experience, and improve delivery quality across SVS, CAIT, and related Test and Validation engagements. The same source states that the long-term transition moves from CXTM toward a more integrated, AI-driven validation platform and that those capabilities may later extend into Cisco Support.

Named accountability in the Test and Validation chain
Accountability layer	Named people from allowed sources	What they represent
CXPM requirements	Radha Shastri, Patrick Pless, Mac Carr	Offer definition and requirements input
CX Engineering execution	Richard Froom team, Rosilina Varughese	Tooling and platform-build responsibility
Delivery leadership context	Wes Moss	Example US delivery leadership context

Allowed sources do not fully specify every formal title in this chain. This file preserves names and role context without overclaiming unsupported organizational detail.

Cross-domain connections: Radha Shastri Connects to: SVS and CAIT (T&V offers) via Cisco PS Transactional / Cisco PS Subscription. Engineering counterpart: Rosilina Varughese (AVF/CXTM). Reports to: Patrick Pless (T&V lead) → Milton Hilliard (CXPM). [See cx-pm-and-product-strategy.md -> Radha Shastri section]

Cross-domain connections: Patrick Pless Connects to: SVS, CAIT, and C&R (T&V offers) via Cisco PS Transactional and Cisco PS Subscription. Engineering counterpart: Rosilina Varughese (AVF/CXTM under Richard Froom). Reports to: Milton Hilliard (CXPM). T&V lead under Milton Hilliard; peer to Greg Leider (SaC lead). [See cx-pm-and-product-strategy.md -> Patrick Pless section]

Cross-domain connections: Mac Carr Connects to: SVS and CAIT (T&V offers) via Cisco PS Transactional / Cisco PS Subscription. Engineering counterpart: Rosilina Varughese (AVF/CXTM). Reports to: Patrick Pless (T&V lead) → Milton Hilliard (CXPM). [See cx-pm-and-product-strategy.md -> Mac Carr section]

Cross-domain connections: Richard Froom Connects to: AVF/CXTM (T&V tooling) + CAF/NaC API/SaC AI Assistant (SaC tooling) via SVS (PS Transactional), CAIT (PS Subscription), SaC (PS Subscription) to theater PS teams and CX Centers. CXPM counterpart: Greg Leider (SaC lead; T&V owned by Patrick Pless, peer to Greg, both under Milton Hilliard). On-prem lead for Cisco IQ (CAF OVA deployment, SaC AI Assistant). Reports to: Bhaskar Jayakrishnan. [See cx-engineering.md -> Richard Froom section]

Cross-domain connections: Rosilina Varughese Connects to: CXTM and AVF (engineering ownership) via SVS (Cisco PS Transactional) and CAIT (Cisco PS Subscription) to Wes Moss (Americas delivery, CX Centers) and Cisco IQ (AVF runtime, GA Q4 FY26). Product counterparts: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. Engineering manager: Richard Froom. [See cx-engineering.md -> Rosilina Varughese section]

Cross-domain connections: Wes Moss Connects to: SVS (Cisco PS Transactional) and CAIT (Cisco PS Subscription) via Cisco IQ (AVF runtime). CXPM counterparts: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. Delivery counterpart: Eric McDonald (Sr Director CXC Americas PS Delivery). Reports to: Buffy Ransom (SVP CX Centers). [See cx-org-structure.md -> Wes Moss section]

Cross-domain connections: CXTM (CX Test Automation Manager) Built by: Rosilina Varughese under Richard Froom (CX Engineering). Product direction owned by: Patrick Pless, Radha Shastri, Mac Carr (CXPM T&V team). Enables: CAIT (Cisco PS Subscription) and SVS (Cisco PS Transactional). Transitioning to: AVF on Cisco IQ (GA Q4 FY26). [See cx-engineering.md -> CXTM section; cisco-iq-platform.md -> AVF runtime section]

CAIT and SVS comparison table
Offer	Offer type	Commercial vehicle	Delivery pattern	Engineering enablement	Platform runtime
CAIT	Test and Validation	Cisco Professional Services Subscription (formerly LCS)	Delivered through theater and center resources	CXTM moving toward AVF	Increasingly on Cisco IQ
SVS	Test and Validation	Cisco Professional Services Transactional (formerly PS-T / AS-T)	Delivered through theater and center resources	CXTM moving toward AVF	Increasingly on Cisco IQ

This is the clearest example of the offer-versus-vehicle model. CAIT and SVS are customer-facing offers. Cisco Professional Services Subscription and Cisco Professional Services Transactional are the vehicles through which those offers are sold and delivered. The difference between them illustrates that not all test and validation motions are transactional. CAIT is subscription-oriented and recurring enough to sit in the subscription vehicle, making it an important counterpoint to SVS.

SaC chain as a subscription offer example

Service as Code (SaC) provides a different but equally important transaction pattern. Verified facts place SaC under Cisco Professional Services Subscription. The curated SaC source also states that SaC was explicitly described as part of Lifecycle Services (LCS), which aligns to the current subscription-vehicle framing after the December 2025 rebrand.

Layer	Evidence-backed mapping
Offer	Service as Code (SaC)
Vehicle	Cisco Professional Services Subscription (formerly Lifecycle Services (LCS))
CXPM owner	Greg Leider
CX Engineering tooling	Common Automation Framework (CAF), SaC AI Assistant, NaC API
CX Engineering leadership context	Richard Froom leadership, with Thomas Dominic and Chandini Goli explicitly called out for tool contribution
Delivery value	Automated provisioning, configuration, testing, deployment, and repeatable code-driven operations

Q3 and Q4 Professional Services execution materials reinforce this chain by calling out CAF onboarding on-prem, NaC tool onboarding, SaC AI Assistant capabilities through Cisco IQ, and integration of automation tools into a common execution environment.

Cross-domain connections: Greg Leider Connects to: SaC offer (CAF/NaC API/SaC AI Assistant toolchain) via Cisco PS Subscription to theater PS teams. Also anchors T&V thread: SVS (PS Transactional) + CAIT (PS Subscription) via AVF/CXTM to Wes Moss delivery. CXE counterparts: Thomas Dominic and Chandini Goli (SaC tooling); Rosilina Varughese (T&V/AVF). Reports to: Milton Hilliard (CXPM). [See cx-pm-and-product-strategy.md -> Greg Leider section]

Cross-domain connections: Thomas Dominic Connects to: CAF, NaC API, SaC AI Assistant (SaC toolchain) via SaC offer (Cisco PS Subscription) to theater PS teams (Eric Knipp / Adele Trombetta / Jacqueline Guichelaar) and Cisco IQ (SaC AI Assistant on-prem deployment). Product counterpart: Greg Leider (CXPM SaC lead under Milton Hilliard). Engineering manager: Richard Froom. [See cx-engineering.md -> Thomas Dominic section]

Cross-domain connections: Chandini Goli Connects to: CAF, NaC API, SaC AI Assistant (SaC toolchain) via SaC offer (Cisco PS Subscription) to theater PS teams and Cisco IQ (SaC AI Assistant on-prem deployment). Product counterpart: Greg Leider (CXPM SaC lead). Engineering manager: Richard Froom. [See cx-engineering.md -> Chandini Goli section]

Offer-to-vehicle pattern table
Offer example	Vehicle	Portfolio role	Evidence-based notes
Service as Code (SaC)	Cisco Professional Services Subscription	Automation-led recurring Professional Services offer	User-verified subscription example; rooted in lifecycle consulting and automation motions
Continuous Automation and Integration Testing (CAIT)	Cisco Professional Services Subscription	Subscription Test and Validation offer	Canonical subscription Test and Validation example
Automated Fault Management (AFM)	Cisco Professional Services Subscription	Subscription offer tied to lifecycle operations and automation	User-verified subscription example
Solution Validation Services (SVS)	Cisco Professional Services Transactional	Transactional Test and Validation offer	Time-bound engagement validated by service overview evidence
What these examples prove

Taken together, the examples show four repeatable rules:

Offers are not the same as vehicles.
CXPM defines the offer and requirements.
CX Engineering builds the tooling and platform path.
Delivery runs through theaters, CX Centers, or both, depending on the motion.

They also show why service portfolio documentation must connect to engineering and platform files. A commercial name alone does not explain how CX works. The meaningful unit is the full transaction chain from commercial packaging to runtime enablement.

Professional Services Family

Professional Services is the family focused on expert-led planning, design, implementation, optimization, migration, validation, automation, and outcome attainment. It uses multiple packaging patterns, but the most important current vehicle distinction is Cisco Professional Services Subscription (formerly Lifecycle Services (LCS)) versus Cisco Professional Services Transactional (formerly Advanced Services Transactional (AS-T) and Professional Services Transactional (PS-T)). It is also the part of the portfolio most visibly being transformed by CX Engineering tooling.

The two core vehicle patterns carry different delivery implications. Subscription motions (Cisco Professional Services Subscription) are aligned to recurring consultative outcomes; the theaters are central to delivery with CX Centers contributing where specialized or shared capacity is needed. Transactional motions (Cisco Professional Services Transactional) are project-based and scoped; delivery is similarly theater-led but can span CX Centers for test-and-validation work. In both cases, CX Engineering tooling determines how efficiently and repeatably the offer can be executed at scale.

Per-offer deep-dives

The following subsections provide granular treatment of each named offer surfaced in the corpus. These subsections use v0.3 as the primary source, updated to current naming standards.

Service as Code (SaC)

Service as Code (SaC) is one of the clearest examples of Cisco turning delivery expertise into an automation-backed professional service. It applies software and DevOps methods to infrastructure delivery and operations. It is explicitly positioned as a professional services motion carried through Cisco Professional Services Subscription (formerly Lifecycle Services (LCS)).

What SaC is:

A service model that defines desired infrastructure state as software.
A way to automate provisioning, configuration, testing, and deployment.
A repeatable, code-driven delivery motion.
A professional services offer that turns manual network change into governed, versioned automation.
In the current service description structure, it fits the broader Outcome Services and Scrum Services pattern inside Cisco Professional Services Subscription.

Core SaC value proposition: reduced manual effort, reduced delivery risk, better consistency, faster execution, better scalability, better productivity, and better time to market.

Technical domain coverage cited in the source set:

ACI as Code
NDFC as Code
Meraki as Code
Unified Branch as Code
SD-WAN as Code
ISE as Code
Catalyst Center as Code
NaC API demo and ServiceNow integration patterns

CXPM and CXE accountability pattern:

Greg Leider is the CXPM leader for SaC product management. CXPM defines the offer and requirements; CX Engineering builds the enabling toolchain.
Key CX Engineering tools tied to SaC: Common Automation Framework (CAF), NaC API, SaC AI Assistant, and adjacent toolchain elements NaC validate and NaC test.
Named engineering leadership context: Richard Froom is the key leadership context called out for SaC tooling development; Thomas Dominic and Chandini Goli are explicitly identified as contributors in the verified fact base.

Cisco IQ and SaC: SaC tooling is increasingly integrated into Cisco IQ, especially on-prem. This includes CAF capability enablement on Cisco IQ on-prem and availability and integration of NaC API. The broader goal is to make the as-code toolchain consumable through a governed Cisco IQ environment.

SaC roadmap themes surfaced in the source set: next-generation SaC AI; AI Assistant on-prem air-gapped support; convergence of duplicative services such as IsaaC and ISE as Code; growth in AMER bookings; and shorter deal cycles through better contextual assistance.

Air-gapped environment support: Air-gapped support is strategically important. Existing customers require on-prem AI Assistant access while maintaining data jurisdiction. This is a good example of how CX Engineering platform investment supports commercial growth.

Delivery: SaC is a professional services motion. Theaters are central to delivery. CX Centers can contribute specialized expertise, shared delivery capacity, and engineering-backed enablement.

SaC as a bridge offer: SaC bridges consulting and automation. It also bridges one-time project work and longer lifecycle standardization. It is therefore one of the most important professional services offers for leaders trying to understand where CX is headed.

Executive interpretation: SaC is a professional services offer. Cisco Professional Services Subscription is the vehicle. Cisco IQ is an increasingly important runtime environment. CXPM defines the commercial and product frame. CX Engineering builds the toolchain. Delivery executes the customer outcome.

Cross-domain connections: CAF (Common Automation Framework) Built by: Thomas Dominic and Chandini Goli under Richard Froom (CX Engineering). Product direction owned by: Greg Leider (CXPM SaC lead under Milton Hilliard). Enables: SaC offer. Transacted via: Cisco PS Subscription. Delivered by: theater PS teams (Americas/EMEA/APJC). Runs on: Cisco IQ on-prem (OVA deployment, air-gapped support). Components: GitLab Runner, OpenTofu, NaC API, OneTouch. [See cx-engineering.md -> CAF section; cisco-iq-platform.md -> CAF on-prem section]

Cross-domain connections: NaC API Built by: Thomas Dominic and Chandini Goli under Richard Froom (CX Engineering). Product direction owned by: Greg Leider (CXPM SaC). Enables: SaC offer (RESTful/GraphQL interface to desired-state Git repos). Transacted via: Cisco PS Subscription. Delivered by: theater PS teams. Runs on: Cisco IQ on-prem path. [See cx-engineering.md -> NaC API section; cisco-iq-platform.md -> NaC API integration section]

Cross-domain connections: SaC AI Assistant Built by: Thomas Dominic and Chandini Goli under Richard Froom (CX Engineering). Product direction owned by: Greg Leider (CXPM SaC). Enables: SaC offer (AI-assisted interaction over SaC workflows; MCP-based; VS Code integration). Transacted via: Cisco PS Subscription. Delivered by: theater PS teams. Runs on: Cisco IQ on-prem. [See cx-engineering.md -> SaC AI Assistant section; cisco-iq-platform.md -> on-prem deployment section]

Continuous Automation and Integration Testing (CAIT)

Continuous Automation and Integration Testing (CAIT) is a CX Test and Validation offer transacted through Cisco Professional Services Subscription (formerly Lifecycle Services (LCS)). It is part of the canonical example used to explain offer, vehicle, delivery, tooling, and platform runtime.

Why CAIT matters:

It shows that not all test and validation motions are transactional. Some are recurring or lifecycle-oriented enough to sit in the subscription vehicle.
CAIT is an important counterpoint to SVS.

Commercial interpretation:

Vehicle: Cisco Professional Services Subscription (formerly LCS).
Offer type: professional services subscription-oriented test and validation motion.
Delivery pattern: spans theaters and centers depending on geography and specialized execution need.

Tooling: CAIT historically connects to CXTM and the evolving AVF path. AVF roadmap materials explicitly tie feature parity and customer onboarding to CAIT outcomes. CAIT customers are also specifically referenced as demanding AI capabilities in the tool they access.

Platform: AVF on Cisco IQ is the forward-state runtime path. This is a critical example of a professional services application becoming a platform-hosted app rather than remaining a standalone tool.

Delivery: Canonical mapping says delivery spans CX Centers and CX Delivery. The user example cites Wes Moss in United States delivery context.

CXPM: Test and validation CXPM requirements are associated in the canonical example with Radha Shastri, Patrick Pless, and Mac Carr. CAIT is an offer defined by CXPM and enabled by CX Engineering.

Executive interpretation: CAIT is a strategic proof point that subscription professional services can be deeply tooling-dependent. It is also a proof point that Cisco is trying to platformize premium validation capabilities over time.

Solution Validation Services (SVS)

Solution Validation Services (SVS) is the clearest project-based test and validation offer in the current source set. It is explicitly framed as a transactional, project-based professional services motion and is the canonical example for a Cisco Professional Services Transactional service.

What SVS does:

Simulates a customer's environment in a Cisco-provided lab monitored with Cisco Splunk.
Validates new technologies, applications, and infrastructure changes before production deployment.
Uses Cisco-provided lab infrastructure.
Helps de-risk production rollout.

Lifecycle coverage: design validation; optimization; performance and scalability; high availability; resiliency; interoperability and capacity; software certification; migration validation; compatibility testing with third-party platforms.

Tooling:

Automated Validation Framework (AVF)
Spirent traffic generators
Impairment generation tools
Agentic AI-enriched as-code methodologies
Business entity interlocks

Commercial interpretation:

Vehicle: Cisco Professional Services Transactional (formerly AS-T / PS-T).
Offer type: project-based test and validation engagement.

Delivery: Delivered through professional services structures. Theaters are central. CX Centers also participate. United States delivery leadership context: Wes Moss.

CXPM: CXPM defines the service requirements and outcomes for test and validation. Named CXPM context includes Radha Shastri, Patrick Pless, and Mac Carr.

CX Engineering:

Legacy tool path: CXTM
Forward-state tool path: AVF
Engineering leadership context: Richard Froom team
Execution context: Rosilina Varughese

Platform: AVF is moving onto Cisco IQ. The runtime model shifts from fragmented standalone tools toward a platform-hosted application, which matters for entitlement awareness, reuse, telemetry, governance, and long-term scale.

Quantitative proof points:

Potential validation cost reduction of 40 to 80 percent versus in-house validation.
Material pull-through potential from support upsell and professional services attach.
AVF efficiency upside framed as both margin expansion and delivery-capacity expansion.

Why SVS matters strategically: It is a premium professional services motion. It creates direct pull-through from premium support. It provides a visible use case for AVF investment. It demonstrates how CX Engineering tooling can improve both capacity and margin.

Executive interpretation: SVS is the cleanest example of the CX services chain: offer, vehicle, theater delivery, CXPM requirement definition, CX Engineering toolchain, Cisco IQ runtime.

Automated Fault Management (AFM)

Automated Fault Management (AFM) is a proactive professional services motion focused on fault detection and remediation guidance. AFM is transacted through Cisco Professional Services Subscription (formerly Lifecycle Services (LCS)). AFM is currently in Ready to Bid (RTB) status.

What AFM does:

Detects syslog-based faults on customer devices.
Generates near real-time alerts.
Provides remediation recommendations.
Captures diagnostic data at event time.
Automates case or service request creation toward the appropriate Cisco support team.
Offers API integration into customer workflows.

Why AFM matters:

It is a strong example of proactive service rather than reactive issue handling.
It links professional services value to ongoing operational outcomes.
It sits close to the boundary between support and professional services, which makes it strategically interesting.

Commercial interpretation:

Vehicle: Cisco Professional Services Subscription (formerly Lifecycle Services (LCS)).
Offer type: subscription offer tied to lifecycle operations and automation.

Lifecycle status: The current AFM app is described as in run-the-business or sustenance mode. Continued support includes incident resolution, delivery support, new deployments or demos, bug and vulnerability fixes, and periodic signature improvements. Net-new feature enhancement is not the current emphasis for the existing AFM app.

Forward-looking direction: Forward investment is shifting toward newer AI and CVI-style directions. AFM should therefore be read as both a current service and a pointer to future proactive support and observability motions.

Delivery: AFM is a professional services motion carried through a subscription vehicle. Theaters are important for delivery. CX Centers may participate where ongoing support-like operational motions intersect.

Engineering: AFM sits near platform themes such as fault ingestion, correlation, Connector, OpenTelemetry, and Cisco IQ on-prem adjacency. It is also mentioned in the broader fault ingestion alternative set in IQ Automation Environment (formerly DAE) materials.

Executive interpretation: AFM is valuable not only because of current delivery. It also shows how CX services can move from expert-led monitoring toward automated, event-driven, guidance-backed operations.

Other PS Offers

Not every relevant professional services construct has a dedicated section above. The following captures other important professional services elements surfaced in the source set.

Outcome Services: The consultative, business-outcome-oriented core of the newer professional services service description. They carry forward the logic previously expressed through LCS business outcomes. In the canonical model, they should be treated as Cisco Professional Services Subscription-aligned offers.

Expert-as-a-Service: Provides consulting engineer and solution architect access aligned to a technology, architecture, or solution. It supplements broader service motions and fits naturally with the Cisco Professional Services Subscription model.

Attached Services: The third core service type inside the Professional Services subscription structure. It aligns consultative work to a specific Cisco product or family of products. Categories include onboarding, implementation, adoption, and optimization of Cisco products and features. It complements broader Outcome Services and lighter-weight Outcome Scale motions by anchoring work to a named product domain rather than a broad business outcome. Newer roadmap materials use PS-A language for attached patterns.

Outcome Scale: A smaller-scale or lighter-weight version of broader consultative activity. It appears as a newer professional services construct in the service description and should be read as part of the subscription consultative continuum.

Scrum Services: Add-on consultative capabilities within the Cisco Professional Services Subscription model. Activity areas include planning, design, implementation support, test planning, test execution, security assessment, cloud transformation, observability, SaC, and assurance. They are not standalone hourly time-and-materials services.

Migration Automation: A delivery capability and service enabler for professional services. It supports discovery, config conversion, service validation, execution, and topology visualization. It is not itself a single commercial vehicle. It underpins multiple professional services outcomes.

Cross-domain connections: Migration App Built by: Manish Jain (CX Engineering). Product direction owned by: [TBD]. Enables: migration automation delivery. Runs on: Cisco IQ. Transacted via: [TBD -- likely PS Transactional for project-based migrations]. [See cx-engineering.md -> Manish Jain / Migration App section]

MOP Automation: Converts Network as Code models into CLI outputs and supports automated Method of Procedure generation in conjunction with document tooling. Like Migration Automation, it is a delivery capability more than a standalone commercial brand in the current source set.

Digitized Delivery: The umbrella for documentation automation, requirements gathering, workflow orchestration, and agentic delivery steps. It is strategically important because it compresses cost and time across the professional services lifecycle.

Cross-domain connections: Digitized Delivery Built by: Sastry Kuchimanchi org (CX Engineering). Provides: document automation, workflow orchestration, agentic delivery for PS lifecycle tasks. Enables: PS Subscription delivery. CXPM owner: [TBD]. [See cx-engineering.md -> Sastry Kuchimanchi / Digitized Delivery section]

Delivery Intelligence: Focuses on project insights, resource management, forecasting, over-delivery detection, upsell logic, and margin improvement. It is an internal delivery capability that improves how professional services are staffed and governed. It supports both Cisco Professional Services Subscription and EA-connected motions in the source set.

Cross-domain connections: Delivery Intelligence Built by: Sastry Kuchimanchi org (CX Engineering). Provides: project insights, delivery forecasting, margin analysis. Enables: PS subscription delivery programs. CXPM owner: [TBD]. Runs on: Cisco IQ (Splunk-integrated). [See cx-engineering.md -> Sastry Kuchimanchi / Delivery Intelligence section]

Compliance and Remediation (C&R): C&R appears as a CXTM and AVF use case focused on managed config changes, software updates, and change validation. Exact commercial vehicle in the current source set is not fully confirmed. It is clearly part of the broader professional services and validation domain.

Compliance and Remediation (C&R) cross-file connections: T&V offer (user-verified). CXPM owner: Patrick Pless (T&V lead, under Milton Hilliard). CXE tools: CXTM and AVF (Rosilina Varughese under Richard Froom). Vehicle: [TBD — PS Subscription or PS Transactional; see TBD-05]. Delivery: theater PS teams (Eric Knipp / Adele Trombetta / Jacqueline Guichelaar) and CX Centers (Wes Moss). Cisco IQ surface: AVF app (same runtime as SVS and CAIT). [See cx-engineering.md -> C&R/AVF section] [See cx-pm-and-product-strategy.md -> Patrick Pless] [See cx-org-structure.md -> theater delivery]

Plan, Design, Implement (PDI): Appears in roadmap examples as a professional services motion for selected architectures. Some roadmap rows explicitly call out Cisco Professional Services Transactional for secure AI factory solution PDI. Generic PDI-to-vehicle mapping across the entire portfolio is not fully confirmed across all cases.

Why these other PS motions matter: They show that professional services is not one monolithic offer. It is a layered portfolio of customer-facing offers and internal delivery capabilities. The offers generate revenue directly. The capabilities improve margin, scale, and consistency across many offers.