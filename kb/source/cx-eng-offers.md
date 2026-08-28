CXE and the Offer-to-Delivery Chain
Why this section matters

The most important tribal knowledge in CX is often not the name of a team or tool. It is the connection from offer definition to engineering build to delivery execution to customer outcome. CX Engineering is the middle of that chain. The organization is not simply building internal tools; it is building the technical execution layer that turns CX offers into deliverable, scalable, and increasingly agentic experiences on Cisco IQ and adjacent CX platforms.

The recurring operating pattern across professional services materials, Cisco IQ roadmaps, and user-verified canonical examples is:

Offer definition -- commercial vehicle -- CXPM requirements -- CX Engineering tooling and platform capability -- Cisco IQ runtime or adjacent CX workflow -- delivery execution and customer consumption.

The canonical model
Step	Question	Typical owner
1	What customer problem or outcome are we selling	CXPM
2	How is it commercially packaged	Service portfolio and offer management, using vehicles such as Cisco Professional Services Subscription (formerly Lifecycle Services / LCS) or Cisco Professional Services Transactional (formerly Advanced Services Transactional / AS-T and Professional Services Transactional / PS-T)
3	What software, automation, data, or AI is required to deliver it at scale	CX Engineering
4	Who executes with the customer	CX Theaters and/or CX Centers
5	What customer outcome is created	Customer receives validated, supported, automated, or optimized result

Cisco IQ is the runtime surface for customer and delivery experiences, while CX Engineering provides the applications, connectors, common services, data foundations, and AI frameworks that make those experiences possible.

Canonical example 1: SVS
Element	SVS mapping
Offer	Solution Validation Services (SVS)
Offer family	Professional Services
Vehicle	Cisco Professional Services Transactional (formerly Advanced Services Transactional / AS-T and Professional Services Transactional / PS-T)
CXPM role	Defines test and validation requirements and desired outcomes
Named CXPM examples in this domain	Radha Shastri, Patrick Pless, Mac Carr
CXE tooling path	CXTM today, transitioning to AVF on Cisco IQ
CXE execution context	Richard Froom team context, including Rosilina Varughese callout in user mapping
Delivery organization	CX Centers and/or theater-based CX Delivery, with Wes Moss given as a US delivery example
Customer outcome	Lower-risk change execution, validated designs, faster adoption, fewer production surprises
SVS chain in plain language
CXPM defines what validation outcomes the offer must deliver.
The service is sold as a project-oriented professional services engagement through Cisco Professional Services Transactional (formerly Advanced Services Transactional / AS-T and Professional Services Transactional / PS-T).
CXE provides the automation backbone through CXTM today and increasingly AVF on Cisco IQ.
AVF is the entitlement-aware Cisco IQ runtime surface that connects CX Engineering build work to actual delivery execution by customer and Cisco personas.
Delivery engineers run the tests, interpret the output, and manage the customer engagement.
The customer gets validation with automation, lower risk, and faster time to confidence.
Canonical example 2: CAIT
Element	CAIT mapping
Offer	Continuous Automation and Integration Testing (CAIT)
Offer family	Professional Services
Vehicle	Cisco Professional Services Subscription (formerly Lifecycle Services / LCS)
CXPM role	Defines recurring test and validation requirements
CXE tooling path	Assessment and validation capabilities converging around Cisco IQ and AVF; AVF runs as a Cisco IQ application consumed by delivery and/or customer personas based on entitlement
Delivery organization	Centers and/or theater delivery engineers
Customer outcome	Subscription-style validation and assurance for complex AI infrastructure environments
Why CAIT matters in the chain
It shows the difference between offer and vehicle: CAIT is a customer-facing offer; Cisco Professional Services Subscription (formerly Lifecycle Services / LCS) is the subscription commercial vehicle carrying it.
The same validation technology base -- AVF on Cisco IQ -- can support both project-based and subscription motions.
A cited $5 million pipeline linked to CAIT demand for AI-enabled tooling demonstrates how CX Engineering investment turns into delivery economics.
Canonical example 3: SaC
Element	SaC mapping
Offer	Services as Code (SaC)
Offer family	Professional Services
Vehicle	Cisco Professional Services Subscription (formerly Lifecycle Services / LCS)
CXPM lead	Greg Leider
CXE tools	Common Automation Framework (CAF), SaC AI Assistant, Network as Code Application Programming Interface (NaC API)
CXE leadership context	Richard Froom, with explicit contributions by Thomas Dominic and Chandini Goli
Delivery use	Engineers and architects use code-driven workflows to automate provisioning, validation, and change execution
Customer outcome	Faster, more repeatable delivery with less manual risk, and stronger documentation and governance
SaC chain in plain language
CXPM defines a recurring professional services offer based on software-driven delivery.
The offer is sold through Cisco Professional Services Subscription (formerly Lifecycle Services / LCS).
CXE builds the execution stack: SaC AI Assistant delivered through Cisco IQ on customer premises; CAF with support for Amazon Web Services (AWS) Amazon Machine Image (AMI) and Software-Defined Wide Area Network (SD-WAN); and NaC API with integration of CAF and related SaC capabilities into Cisco IQ on-prem.
Delivery uses the stack in customer environments.
Customers receive faster, more standardized network automation outcomes.
Canonical example 4: AFM
Element	AFM mapping
Offer or service capability	Automated Fault Management (AFM)
Offer family	Support-adjacent or service-aligned capability
Vehicle	Cisco Professional Services Subscription (formerly Lifecycle Services / LCS) in the current canonical framing; historical Business Critical Services (BCS) wording may persist in legacy artifacts
CXE tooling	AFM application on Cisco IQ, event detection, remediation, and case creation flows
Delivery use	Operational support and service teams leverage the tooling and outputs
Customer outcome	Faster detection, faster routing, lower troubleshooting overhead
AVF as a delivery multiplier

The professional services commit materials make the strategic intent explicit.

AVF (Automated Validation Framework) is positioned as the next-generation test and validation platform on Cisco IQ, replacing a fragmented delivery tool set and supporting a longer-term move away from CXTM.
The expected value is not workforce reduction. The stated model is capacity multiplication: efficiency gains are split between margin improvement and reinvested delivery capacity.
AVF scope covers SVS, CAIT, and Compliance and Remediation (C&R) use cases.
The work is tied directly to pipeline growth, including a cited $5 million pipeline linked to CAIT demand for AI-enabled tooling.
The CXTM to AVF transition is one of the clearest examples of CX Engineering strategy in motion: retain proven test automation scale and reusable assets from an established professional services tool, then converge that value into a modular Cisco IQ application model that can be entitlement-aware, reusable, and aligned to long-term platform standards.
Broader Professional Services digitization

The Q4 professional services concept materials frame the target state as an AI-powered lifecycle delivery framework spanning prepare, plan, design, implement, operate, and optimize. CX Engineering is expected to digitize multiple layers of delivery:

discovery and assessment
requirements and design artifacts
migration execution and validation
rollback and incident workflows
health checks and performance monitoring
data foundation and work-artifact generation

Examples named in the execution materials include: AVF for test and validation; Test Execution Engine (TEE) and Large Language Model (LLM) proxy integration; CXTM migration and feature parity work; SaC common tools including SaC AI Assistant, CAF, and NaC API; IQ Automation Environment (formerly DAE), Method of Procedure (MOP) automation, digital documentation integration, and related delivery workflow components.

In other words, the organization is building the digital delivery engine behind modern Cisco Professional Services.

Offer-to-delivery chain patterns CXE enables repeatedly
Pattern	CXE contribution
Productized validation	Converts engineering knowledge into reusable validation assets and applications
Digital delivery	Converts templates, documentation, and scripts into software-assisted delivery workflows
Support automation	Converts support actions into deterministic and AI-assisted flows
AI-assisted guidance	Converts data and knowledge into contextual prompts, recommendations, and summaries
On-premises enablement	Makes platform and app capabilities deployable for regulated or disconnected customers
Why this matters strategically

CX Engineering is the bridge between three worlds:

World	What CX Engineering provides
CXPM and portfolio strategy	A way to translate offer intent into software, automation, and governed platforms
Cisco IQ platform strategy	A steady pipeline of applications, assistants, and common services that make Cisco IQ a real operating platform rather than a brand label
Delivery and customer execution	Practical tooling, runtime surfaces, and data-driven workflows that delivery teams can use to produce service outcomes
What to remember
CX Engineering is the software and intelligence layer between CXPM and delivery.
Without CX Engineering, offers stay people-dependent and fragmented.
With CX Engineering, offers can scale, reuse increases, margin improves, and customer experience becomes more consistent.
Offer strategy starts in CXPM. CX Engineering translates that strategy into AVF, CXTM, CAF, SaC AI Assistant, NaC API, and other enabling assets. Those assets increasingly run on Cisco IQ. Delivery teams use them to execute customer work with more scale, consistency, and AI assistance.
Over time, the same engineered capabilities can extend from professional services into Cisco Support, showing why CX Engineering sits at the center of CX transformation rather than at the edge of it.
CXE and Cisco IQ: The App Platform Model
Core idea

CX Engineering is moving toward an app platform model. In that model, teams do not build isolated tools. They build applications on a common platform. Cisco IQ is the primary expression of that model.

Layers of the model
Layer	What it does	Example components
Experience layer	Presents consistent UX across apps and personas	Polarity UI, SaaS and on-premises UI, generative UI
Application layer	Delivers end user capabilities	Assets, assessments, Automated Validation Framework (AVF), AI assistants, troubleshooting
Common services layer	Removes duplicated implementation work	Messaging, semantic router, AI assistant service, secrets manager
AI framework layer	Standardizes assistant and agent patterns	Agent marketplace, prompt registry, streaming, tool exposure, Agent-to-Agent (A2A) and Model Context Protocol (MCP) support
Data layer	Makes data ingestible, queryable, and shareable	Data Fabric, ETL, OpenSearch, Trino, BAQS
Identity and entitlement layer	Controls who can do what	IAM, partner roles, application and resource entitlements
Connectivity layer	Connects customer environments and SaaS	Connector, IQ Link (formerly cloud assist), rules packages
Reliability and delivery layer	Keeps the platform live and shippable	SRE, observability, NOC, CI/CD, unified release
Why the app platform model matters

The app platform model reduces duplicated engineering effort and creates consistent security and governance across all applications. It makes SaaS and on-premises parity more feasible and lets AI capabilities be exposed once and reused many times. It simplifies onboarding for new application teams and makes platform-level investments economically leveraged.

The formal Cisco IQ developer path demonstrates that this is an actual app platform and not just an architecture slogan. Teams are onboarded through CI/CD Setup, Platform Registration, First Deployment, Application Status, and Developer Studio, with shared services including Grants and Access Control, Artifact Registries, and CDRO (Release Orchestration).

Example of the app platform model in practice
App or capability	Platform dependency pattern
Assets app	Uses identity, Data Fabric, shared UX, connector-driven ingestion, SRE operations
Cisco IQ AI Assistant	Uses AI framework, common services, UX, identity, app-level data access
AVF	Depends on Cisco IQ runtime, UI, data, connector, SRE, on-premises packaging
Troubleshooting app	Uses AI sub-agents, data sources, case context, entitlement-aware access
Assessment apps	Use data models, APIs, common capabilities, report generation, deterministic and AI logic
Entitlement-aware application model

This is one of the most important conceptual shifts for professional services leaders. Traditional delivery tools are often team-specific. The Cisco IQ model makes capability exposure dependent on user role, entitlement, and service context. That means the same platform can support customers, Cisco delivery engineers, partners, and internal support users while still controlling what each persona sees and can execute.

One concrete example from the accuracy-verified facts: AVF runs as a Cisco IQ app consumed by customer and/or CX delivery personas based on entitlement context. The application is not a fixed-persona tool -- it surfaces what the entitlement grants.

Partner and persona readiness

Partner role support is an explicit engineering workstream. Admin and viewer partner role types were being created for Cisco IQ. This matters because CX delivery increasingly spans partner-assisted motions. It also matters because some service capabilities become more valuable when customers and partners share a common application plane.

SaaS and on-premises parity by design

The platform strategy explicitly calls for SaaS and on-premises parity by design. This does not mean instant parity on every feature. It means architecture, APIs, and shared components should support both models wherever practical. On-premises customer environments are not edge cases. They are a major product requirement for regulated customers and sensitive service contexts.

IQ Link (formerly cloud assist) and hybrid control patterns

IQ Link (formerly cloud assist) is a practical bridge pattern. It allows some central management or orchestration benefits from SaaS while keeping local execution or data handling where required. The connector model and app manager work are critical to this approach.

The operational pattern is explicit in platform documentation and QBR materials: Cisco IQ on-premises can bundle app lifecycle services, deployment architecture, and IQ Link (formerly cloud assist) connectivity so the same app model can work in tethered and air-gapped customer environments. This is a strong example of CX Engineering building for real customer deployment constraints rather than idealized cloud-only assumptions.

AI tool and agent model inside Cisco IQ

AI assistant capabilities are being exposed through MCP-style tools. The platform includes an agent marketplace. Platform APIs can be registered as AI tools. Prompt registries and streaming support are being standardized. Authorization for AI agents is built into the IAM model. A2A protocol support is included alongside MCP in the AI platform services layer. This means Cisco IQ is evolving into a governed agent platform, not just a GUI platform.

Why AVF belongs on Cisco IQ

Validation is becoming app-based and entitlement-aware. AVF benefits from common identity, data, UI, and deployment services. It needs SaaS and on-premises reach. It benefits from agentic and AI-enhanced workflows and from common observability and release engineering. Cisco IQ provides all of those things, which is why the architectural direction points toward AVF as a native Cisco IQ application rather than a standalone delivery tool.

Why SaC tools are increasingly relevant to the model

Service as Code (SaC) tooling -- including the Common Automation Framework (CAF), SaC AI Assistant, and Network as Code Application Programming Interface (NaC API) -- requires strong repository integration, automation execution, policy handling, and customer premise deployment flexibility. The Cisco IQ model is the natural place to unify assistant, API, and deployment patterns around those needs. Not every SaC tool will be a native Cisco IQ app immediately, but the architectural direction clearly points toward increasing platform alignment.

What breaks if the model is not adopted consistently
Failure mode	Effect
Teams recreate identity and data access logic	Inconsistent security posture, duplicated effort
On-premises packaging becomes bespoke	Expensive, fragile, slow to release
AI capabilities get fragmented	No reuse; governance gaps
UX becomes inconsistent	Persona trust and experience degrade
Supportability drops	Incidents harder to diagnose and resolve
Release cadence slows	Platform economics weaken
What new leaders should watch

New leaders onboarding to CX Engineering should monitor the following platform health indicators:

API consistency across applications
Entitlement model maturity
Connector simplicity
Shared services adoption rates
On-premises readiness
App onboarding time
Observability completeness
AI evaluation and governance