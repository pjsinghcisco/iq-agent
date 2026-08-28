Team Structure and Platform Responsibilities

CX Engineering operates as a layered system rather than a single monolithic engineering team. At the top level, the organization has published sub-teams with distinct responsibilities. Quarterly business review materials then reveal how those teams translate into platforms, shared services, applications, reliability engineering, and delivery tooling.

Published team structure

The CX Engineering site organizes the operating structure into six named sub-teams.

Team	Leader	Published responsibility	Strategic reading
Platform Infrastructure and Services	Ran Ilany	Builds a scalable and flexible CX Platform with a shared framework-centric approach for internal and external use cases.	Reusable platform layer for Cisco IQ and adjacent CX applications.
Applications and Data Foundation	Chris Dexter	Owns TAC technology ecosystem strategy, backend engineering for asset and service stacks, related support systems, and CX Data Foundation.	Main application and data execution layer for support and lifecycle use cases.
Professional Services Infrastructure	Richard Froom (QBR-confirmed; SharePoint page returned 404 at capture time)	QBR materials show this sub-team covers field automation, test and validation tooling (CXTM, AVF), SaC common tools, and adjacent delivery engineering.	Supports professional-services-oriented enablement and tooling; detailed functional signals visible in execution commit materials.
AI Engineering	Shubha Pant	Oversees AI model design and evaluation frameworks, internal consulting, and incubation.	AI capability and experimentation layer for the portfolio.
Engineering Operations	Smita Nambiar	Owns technical program management, documentation, and development process governance.	Provides execution cadence, governance, and delivery controls.
System Architecture	David White, Nadhem Al-Fardan, Renato Quedas	Distinguished Engineer group ensuring consistent architectural principles and implementation.	Acts as the architectural control plane across the organization.
Platform and application responsibilities visible in quarterly reviews

Quarterly business review material gives a more operational view of what CX Engineering actually carries.

Responsibility area	Source-backed examples
Cisco IQ platform and apps	Assets, assessments, troubleshooting, AI assistant, Cisco IQ Connector, on-prem packaging, and platform migration work.
Common platform services	Identity and access management, role-based access control, entitlements, notifications, semantic routing, messaging, secrets management, and API consistency.
Data platform	CX Data Foundation, Data Fabric, searchable data store, multitenancy, event triggers, and ETL testing.
AI platform services	Agent marketplace, agent hosting, AI agent authorization, support for Agent-to-Agent (A2A) and Model Context Protocol (MCP) toolkits, prompt registry, and third-party model support.
Reliability engineering	End-to-end testing, observability, performance testing, analytics and reporting, 24x7 operations, and infrastructure scaling.
Professional and managed service tooling	Automated Validation Framework (AVF), CX Test Automation Manager (CXTM), Test Execution Engine (TEE), IQ Automation Environment (formerly Distributed Automation Environment / DAE), Common Automation Framework (CAF), Network as Code Application Programming Interface (NaC API), MOP automation, and digital delivery tooling.
Platform inventory at a glance
Platform or tool	Primary purpose	Primary CX motion	Deployment model	Strategic status
Cisco IQ	Shared platform and app environment for support and selected services workflows	Support Services and selected Professional Services	SaaS and on premises	Core strategic platform
CX Test Automation Manager (CXTM)	Network validation and test automation at scale	Professional Services, especially test and validation	Existing operational environment	Established tool, transition source for AVF
Automated Validation Framework (AVF)	Next-generation validation capability on Cisco IQ	Professional Services, especially SVS and CAIT	Cisco IQ SaaS and on premises trajectory	Strategic convergence target
Cisco IQ Assessment Framework	Common model for building, delivering, and tracking assessments	Support Services and Professional Services assessments	Cisco IQ aligned	Foundational methodology and architecture
Services as Code (SaC) AI Assistant	AI productivity layer for configuration and automation workflows	Professional Services under Cisco Professional Services Subscription (formerly Lifecycle Services / LCS)	Connected and customer premise variants	Active expansion
Common Automation Framework (CAF)	Execution and CI/CD framework for Services as Code	Professional Services under Cisco Professional Services Subscription (formerly Lifecycle Services / LCS)	OneTouch, Standard, air-gapped, non-air-gapped	Active delivery platform
NaC API	Programmatic interface to desired-state network config repositories	Professional Services and automation integration	Containerized deployment	Architecture ownership transitioned to CXE
Automated Fault Management (AFM)	Proactive syslog fault detection and automated response	Cisco Professional Services Subscription (formerly Lifecycle Services / LCS) aligned service	Existing app, sustainment trajectory	Run the business and sustainment
CX Assistant for Renewals and Adoption	Conversational insights for sellers and adoption motions	Recurring revenue and customer success	Console-based, expanding platform alignment	Growth enabler
Cisco AI Assistant for Support	AI-assisted support interaction and case workflow help	Support Services	Cisco IQ, in-product, and other channels	Scaling platform capability
AI Assistant for TAC Engineers	Engineer workflow augmentation in support operations	Support Services	Existing support channels, Cisco IQ troubleshooting trajectory	Strategic support capability
CX Connector	Data collection and secure connectivity between customer environments and Cisco IQ	Support and on-premises enablement	On premises and IQ Link (formerly cloud assist)	Essential platform bridge
SLAM	AI-assisted software recommendations and impact analysis	Support and Professional Services assessments	Existing application	Important adjacent capability
SLIC	Structured execution framework for intellectual capital	Support and Professional Services assessments	Reusable execution engine	Strategic IC standardization enabler
Script Manager	Field script execution and insight environment	Professional Services and field automation	On-premises EFT to broader platform path	Emerging enablement tool

Cross-domain connections -- Cisco AI Assistant for Support Built by: Chris Dexter / Koree Mires org (CX Engineering). Product direction owned by: Vikram Rao (CXPM Platform and Tools). Enables: TAC support workflows and case resolution. Delivered by: CX Centers / TAC (Buffy Ransom). Runs on: Cisco IQ (Cisco Support Standard and Signature tiers). [See cisco-iq-platform.md -> Support AI section, service-portfolio.md, cx-org-structure.md]

Cross-domain connections -- CX Assistant for Renewals and Adoption Built by: Shubha Pant's team (VP Data and AI/ML, CX Engineering). Product direction owned by: Vikram Rao (CXPM Platform and Tools). Enables: seller productivity, renewals insights, adoption signals. Delivered to: Lavanya Gopalakrishnan (Customer Success) and Emma Carpenter (RRA). Runs on: Cisco IQ. [See cx-pm-and-product-strategy.md, cx-org-structure.md -> CS/RRA sections]

Charter themes by functional cluster
Functional cluster	Evidence-backed charter themes
Platform core	Identity and Access Management (IAM), on-prem support, observability, end-to-end testing, application support, API consistency, identity and entitlement
Data foundation	Data Fabric, searchable data store, multi-tenancy, Extract Transform Load (ETL) load testing, query performance, application data access
AI stack	Agent marketplace, agent hosting, model design and evaluation, internal AI consulting, incubation
Common services	Lifecycle services, messaging service, secrets manager, developer workflow support
Support engineering	TAC ecosystem design, Asset Insights, sentiment and renewal-risk analysis, AI assistants for support roles
Professional services and field automation	CXTM, AVF, LevelUp, [TBD exact expansion] (NCCM), on-prem upgrade workflows, app lifecycle management for Cisco IQ on-prem
Resource allocation and capacity concentration

The Q2 FY26 QBR headcount view is important because it shows what the organization treats as core, not just what it names in org charts.

Focus area	Q2 FY26 signal	What it says about CXE priorities
Cisco IQ and related foundations	42 percent of resources	Platform convergence is the central bet
Support automation and TAC workflows	33 percent of resources	Customer experience transformation in support remains a major scale lever
Renewals and adoption AI	8 percent of resources	Revenue and value realization use cases are strategically important but smaller in team size
CMS tooling and optimization	7 percent of resources	Managed services economics and workflow efficiency remain material
Administrative and run-the-business work	Smaller but visible	CXE is still carrying legacy sustainment, compliance, and operating overhead

This allocation reinforces that Cisco IQ is not a side project. It is the central engineering program around which multiple supporting teams and service-enablement streams are organized.

Engineering Operations as a scaling layer

The presence of a named Engineering Operations team with a visible bench of program managers signals that CX Engineering treats execution machinery as part of the product-delivery system. That is consistent with the broader aspiration language around technical excellence and efficient execution. It also helps explain how a cross-domain portfolio can coordinate platform work, offer-enablement work, and release discipline without fragmenting into isolated sub-organizations. In the QBR, Smita Nambiar's area specifically owns resource planning visibility, standardized Jira taxonomy and workflow, centralized program charters, and execution transparency.

How the layers fit together

The platform core provides identity, entitlement, observability, data, messaging, and AI framework capabilities. Application teams build use cases such as assessments, assets, renewals, adoption assistants, troubleshooting, and support workflows on top of that substrate. Site reliability engineering functions harden the environment through test frameworks, performance engineering, status reporting, and 24x7 operational readiness. Adjacent delivery-enablement streams extend the same engineering base into professional and managed services tooling.

That layered model explains why the organization can support both broad customer-facing applications and narrow internal delivery tools without treating them as separate businesses. CX Engineering is effectively building one shared technical estate with multiple consumption paths. Shared platform and data teams create the common runtime used across CX applications. AI and architecture teams ensure those applications are governed, reusable, and scalable. Professional-services-oriented automation work links engineering output directly to delivery use cases such as validation, remediation, and lifecycle management. This structure lets one organization support both support-centric workloads and offer-linked delivery tooling on Cisco IQ.

CX Engineering to CX Product Management Interface

One of the most important structural facts about CX Engineering is that part of CX Product Management (CXPM) sits inside the same executive span. The canonical rule, confirmed by the user, is straightforward: CXPM defines the offers, while CX Engineering builds the tools, platforms, and applications that support those offers. In practice, the interface is even tighter because Bhaskar Jayakrishnan currently leads CX Engineering and also serves as interim CXPM leader. This is not incidental -- it changes how Cisco CX can move from offer concept to platform capability.

Interim operating model

The user-verified model and the CXPM SharePoint both show Bhaskar Jayakrishnan serving as the interim leader of CXPM in addition to leading CX Engineering. That means the same executive span covers both of these responsibilities:

defining CX offers, portfolio structure, pricing logic, and internal product requirements
building the platforms, tools, and applications that support those offers in the field

Because Bhaskar Jayakrishnan is the interim leader of CXPM, the CXE org structure cannot be explained purely as engineering. The engineering organization is therefore not downstream from product management in the usual sense. There is a much tighter loop between requirement definition and engineering build.

CXPM leaders inside the span
Leader	Charter	Why it matters to CX Engineering
Surbhi Kaul	Offer and Services Product Management	Connects engineering work to core offer definition and revenue logic
Mike Wey	Portfolio Management	Connects engineering to lifecycle governance, transactability, entitlement, adoption, and measurement
Dan McQuade	Partner Offers and Pricing Strategy	Links engineering-enablement work to partner packaging and pricing models
Vikram Rao	CXPM Platform and Tools Product Management	Bridges platform-and-tools offer design with execution across TAC, renewals, customer success, and delivery
Evan Parthenis	CXPM Digital X Product Management	Connects engineering work to growth, automation, and predictive engagement workflows
Hanan Bercu	CXPM Outshift and Lightspin Product Management	Provides product-side guidance on cloud-native and security-oriented platform capabilities within the CX engineering span
Olivia Shone	Product Marketing	Keeps offer messaging and market positioning close to the build and product teams
Tim Szigeti and Vladi Sandler	Technical marketing and consulting-oriented product roles	Add domain expertise near engineering and offer design
Why this structure is strategically important

This structure reduces the distance between offer design and engineering implementation. A product leader can define a new requirement in portfolio, pricing, AI tooling, or Cisco IQ platform capability, and that requirement does not need to cross multiple executive seams before it reaches the build organization. That can accelerate prioritization, simplify tradeoff decisions, and improve alignment between what is sold, what is delivered, and what is technically possible.

It also explains why CX Engineering should be read as more than an application-development group. The organization is part engineering factory, part platform owner, and part execution arm for CXPM strategy. Their presence matters because CXE operates close to the offer definition layer.

The strongest evidence for the CXPM to CX Engineering interface comes from the named offer examples in the source set.

Example	CXPM role	CX Engineering role
Service as Code (SaC)	User-verified context identifies Greg Leider as the CXPM leader for SaC product management	CX Engineering builds enabling tools including SaC AI Assistant, Common Automation Framework (CAF), and NaC API. Engineering ownership is under Richard Froom's leadership, with Thomas Dominic and Chandini Goli explicitly identified as contributors.
Test and Validation offers	User-verified context identifies Radha Shastri, Patrick Pless, and Mac Carr in test and validation product-management context	CX Engineering builds tooling in the CXTM to Automated Validation Framework (AVF) path that delivery teams use to execute those offers. This work is led by Richard Froom's team.
AI-powered lifecycle delivery	CXPM defines the service lifecycle and portfolio outcomes	Engineering materials show the technical realization of that lifecycle as agents, orchestration, data foundations, testing, migration, service validation, and operational insights.

Cross-domain connections -- Greg Leider Connects to: SaC offer (CAF/NaC API/SaC AI Assistant toolchain) -- Cisco PS Subscription -- theater PS teams. Also anchors T&V thread: SVS (PS Transactional) + CAIT (PS Subscription) -- AVF/CXTM -- Wes Moss delivery. CXE counterparts: Thomas Dominic and Chandini Goli (SaC tooling); Rosilina Varughese (T&V/AVF). Reports to: Milton Hilliard (CXPM). [See cx-pm-and-product-strategy.md -> Greg Leider section, service-portfolio.md]

Cross-domain connections -- Radha Shastri Connects to: SVS and CAIT (T&V offers) -- Cisco PS Transactional / Cisco PS Subscription -- Wes Moss (Americas delivery). Engineering counterpart: Rosilina Varughese (AVF/CXTM). Reports to: Greg Leider -- Milton Hilliard (CXPM). [See cx-pm-and-product-strategy.md -> T&V PM section, service-portfolio.md, cx-org-structure.md]

Cross-domain connections -- Patrick Pless Connects to: SVS, CAIT, and C&R (T&V offers) -- Cisco PS Transactional and Cisco PS Subscription -- Wes Moss (Americas delivery). Engineering counterpart: Rosilina Varughese (AVF/CXTM under Richard Froom). Reports to: Greg Leider -- Milton Hilliard (CXPM). [See cx-pm-and-product-strategy.md -> T&V PM section, service-portfolio.md]

Cross-domain connections -- Mac Carr Connects to: SVS and CAIT (T&V offers) -- Cisco PS Transactional / Cisco PS Subscription -- Wes Moss (Americas delivery). Engineering counterpart: Rosilina Varughese (AVF/CXTM). Reports to: Greg Leider -- Milton Hilliard (CXPM). [See cx-pm-and-product-strategy.md -> T&V PM section, service-portfolio.md]

Cross-domain connections -- Wes Moss Connects to: SVS (Cisco PS Transactional) and CAIT (Cisco PS Subscription) -- Cisco IQ (AVF runtime). CXPM counterparts: Patrick Pless, Radha Shastri, Mac Carr (T&V PMs under Greg Leider). Delivery counterpart: Eric McDonald (Sr Director CXC Americas PS Delivery). Reports to: Buffy Ransom (SVP CX Centers). [See cx-org-structure.md -> CX Centers section, service-portfolio.md]

Tension to manage

The same structure that accelerates decision-making also concentrates complexity.

Offer innovation, pricing, platform roadmap, and operational execution can compete for the same leadership attention.
Shared leaders must balance internal platform needs with field-facing delivery requirements.
Interim leadership can speed decisions in the near term, but the long-term steady-state model remains [TBD].

The available evidence supports the functional split and several named examples. It does not provide a full governance calendar or a formal stage-gate framework name, so those details remain [TBD].

How this connects
CXPM defines the offer, buying motion, portfolio structure, and customer value proposition.
CX Engineering converts those requirements into software, workflows, AI capability, and platform services.
Because both sit inside Bhaskar Jayakrishnan's span, the handoff is partially internalized rather than fully cross-organizational.
That internalized handoff is a major reason Cisco IQ and adjacent tooling can be treated as strategic CX assets rather than isolated engineering projects.
This interface is where CX offer theory becomes executable: CXPM determines what the portfolio should do, how it should be packaged, and what customer and partner outcomes it should produce; CX Engineering then builds the reusable technical capability that makes those offers operable at scale.