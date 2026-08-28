Key Platforms and Tools
Platform inventory at a glance
Platform or tool	Primary purpose	Primary CX motion	Deployment model	Strategic status
Cisco IQ	Shared platform and app environment for support and selected services workflows	Support Services and selected Professional Services	SaaS and on premises	Core strategic platform
CX Test Automation Manager (CXTM)	Network validation and test automation at scale	Professional Services, especially test and validation	Existing operational environment	Established tool, transition source for AVF
Automated Validation Framework (AVF)	Next generation validation capability on Cisco IQ	Professional Services, especially SVS, CAIT, and C&R	Cisco IQ SaaS and on premises trajectory	Strategic convergence target
Cisco IQ Assessment Framework	Common model for building, delivering, and tracking assessments	Support Services and Professional Services assessments	Cisco IQ aligned	Foundational methodology and architecture
Test Execution Engine (TEE)	Execution layer for test and validation automation	Professional Services	Adjacent to AVF and CXTM delivery model	Active component in the professional services toolchain
IQ Automation Environment (formerly DAE)	AI-enabled delivery workflow environment for service-pack lifecycle, fault correlation, scripting, and scheduling	Professional Services	Downloadable laptop form factor in Q4, Cisco IQ SaaS alignment targeted Q1 FY27	Active renamed successor to DAE
Services as Code AI Assistant	AI productivity layer for configuration and automation workflows	Professional Services under Cisco Professional Services Subscription (formerly Lifecycle Services / LCS)	Connected and customer premise variants	Active expansion
Common Automation Framework (CAF)	Execution and CI/CD framework for Services as Code	Professional Services under Cisco Professional Services Subscription (formerly Lifecycle Services / LCS)	OneTouch, Standard, air gapped, non air gapped	Active delivery platform
NaC API	Programmatic interface to desired state network config repositories	Professional Services and automation integration	Containerized deployment	Architecture ownership transitioned to CXE
Automated Fault Management (AFM)	Proactive syslog fault detection and automated response	Cisco Professional Services Subscription (formerly Lifecycle Services / LCS) aligned support-like service	Existing application	Run the business and sustainment
CX Assistant for Renewals and Adoption	Conversational insights for sellers and adoption motions	Recurring revenue and customer success	Console based, expanding platform alignment	Growth enabler
Cisco AI Assistant for Support	AI assisted support interaction and case workflow help	Support Services	Cisco IQ, in product, and other channels	Scaling platform capability
AI Assistant for TAC Engineers	Engineer workflow augmentation in support operations	Support Services	Existing support channels, Cisco IQ troubleshooting trajectory	Strategic support capability
CX Connector	Data collection and secure connectivity between customer environments and Cisco IQ	Support and on premises enablement	On premises and IQ Link (formerly cloud assist)	Essential platform bridge
SLAM	AI assisted software recommendations and impact analysis	Support and Professional Services assessments	Existing application	Important adjacent capability
SLIC	Structured execution framework for intellectual capital	Support and Professional Services assessments	Reusable execution engine	Strategic IC standardization enabler
Script Manager	Field script execution and insight environment	Professional Services and field automation	On premises EFT to broader platform path	Emerging enablement tool
Cisco IQ Platform

Cisco IQ is the primary platform program inside CX Engineering. It is both a user-facing product surface and an internal application platform. It supports applications for assets, assessments, troubleshooting, AI assistants, support case experiences, and future delivery use cases. It is intended to unify experiences that were previously fragmented across legacy tools, portals, and isolated service applications. It is being built for both software as a service and on premises deployment, and it is designed to support regional scale, partner roles, customer roles, and evolving AI capabilities.

Cross-domain connections -- Cisco IQ Engineering owners: Bhaskar Jayakrishnan (executive), Chris Dexter (applications/data), Ran Ilany (platform infra), Shubha Pant (AI/ML). Product direction: Vikram Rao and Hanan Bercu (CXPM). Runtime for: AVF (T&V), SaC AI Assistant (SaC), TAC AI / Cisco AI Assistant (Support), CX Assistant for Renewals and Adoption. Entitlement surface for: Cisco Support Basic, Standard, and Signature tiers. GA: IQ SaaS and IQ Link beginning of Q4 FY26; IQ Virtual Appliance (air-gapped) Q1 FY27; IQ Virtual Appliance (tethered) Q2 FY27 (~42% FY26 CXE resourcing). Three deployment modalities: IQ SaaS (cloud), IQ Virtual Appliance (air-gapped), IQ Virtual Appliance (tethered). IQ Link (formerly IQ Cloud Assist) is an add-on to IQ SaaS providing on-premises connectivity via the IQ Connector. [See cisco-iq-platform.md -> Platform Overview section]

Why Cisco IQ matters strategically
It is the shared runtime for the next generation CX application portfolio.
It is the natural place to converge both support and professional services applications.
It provides an entitlement-aware environment and a consistent data and identity model.
It makes reuse possible across applications and reduces the need for each team to recreate foundational services.
It enables customer premise deployment for sensitive or air gapped environments.
It provides the platform basis for future agentic and AI assisted service experiences.
Platform foundations visible in the current model
Foundation layer	What it provides	Examples from current CX Engineering work
Identity and Access Management (IAM)	User login, regional support, entitlements, role based access control, agent authorization	Multi region support, on premises IAM, partner roles, AI agent authorization model
Data Fabric	Ingestion, storage, query, search, ETL, multi tenancy	OpenSearch consumption plane, Trino queries, BAQS unified API, ETL load testing, on premises roadmap
Common Services	Reusable platform services for apps	Messaging service, secrets manager, AI assistant service, semantic router, lifecycle services
AI Framework	Standardized agent and model tooling	Agent marketplace, prompt registry, streaming support, third party model support, A2A and MCP support
Connector layer	Secure communication from customer environment to platform	Single FQDN channel, rules packages, IQ Link (formerly cloud assist), SaaS registration, telemetry engine unification
Observability and SRE	Reliability, telemetry, KPI visibility, 24x7 operations	Platform telemetry, tracing, availability dashboards, external status page, NOC
UI framework	Shared user experience system	Polarity framework, SaaS and on premises UI reuse, generative UI, automation testing
Representative Cisco IQ application domains in the current portfolio
Domain	Representative capabilities
Assets	Asset tags, last day of support dashboards, sub chassis visibility, peer benchmarking
Assessments	Configuration and health assessments, assessment framework, AI sub agents, report generation
Troubleshooting	AI sub agents, support case context, future troubleshooting app trajectory
AI Assistant	Free text questions, case management tasks, support assistant features, agentic tool access
Support workflows	Fast track case status, case management, support metrics, future signature delivery enablement
On premises	Asset app, assessments, LLM proxy, application management, upgrade management
Key Q2 and Q3 signals for Cisco IQ
The platform targeted software as a service general availability in Q4 FY26.
On premises delivery was aligned to a Cisco Live timing target.
API standardization was treated as a high priority engagement.
End to end testing methodology was explicitly called out as ongoing work.
Partner readiness and partner role definition were active dependencies.
AI assistant platform migration to a common AI framework was underway.
Simplifying CX Connector deployment and onboarding was a priority.
Signature delivery requirements were expected to be enabled through Cisco IQ in later phases.
Cisco IQ and legacy transition work

The platform is not being built on a greenfield business landscape. CX Engineering is actively migrating and simplifying away from legacy dependencies. Examples include decommissioning of the Smart Net Total Care (SNTC) portal after customer migration to CX Cloud, reducing CX Cloud dependency for Cisco IQ, consolidating data collection and connectivity technology, modernizing CMS to a Cisco-on-Cisco stack, and preparing applications to run on a consistent Cisco IQ foundation rather than bespoke stacks.

Cisco IQ connector model

The CX Connector is a strategic bridge between customer environments and the SaaS platform. A single communication channel and single fully qualified domain name approach simplifies connectivity. IQ Link (formerly cloud assist) mode packages connector functionality with Cisco IQ on premises. The connector supports rules packages for telemetry collection. Native registration from Cisco IQ SaaS directly into data fabric reduces bespoke integration friction. The telemetry engine is being unified with RADKit code base concepts. This connector model is central to assets, assessments, IQ Link (formerly cloud assist), and hybrid deployment motions.

Connector Q4 FY26 committed scope

Connector investment in Q4 FY26 expands the CX Connector from a telemetry bridge into a richer execution and deployment control plane for Cisco IQ and Signature-tier workflows.

Scope area	Q4 FY26 commitment
AI-triggered execution	On-demand workflows and direct access for automated Signature-tier actions
Device topology data collection	Supports Performance and Capacity graph and topology use cases
Real-time data processing	Enables richer Signature use cases from real-time connector-managed device data
FIPS 140-3 compliance	Compliance work for the connector and the RADKit telemetry engine
Offline migration	Export and import migration from CSPC and CX Agent to Cisco IQ on premises
Universal Discovery Framework	Extends support for additional assets without changing core connector code
Air-gapped Connector support	Telemetry and remote execution for fully isolated deployments
Platform hardening	SNMP parsing, multi-tenancy, upgrade support, and larger message sizes
Cisco IQ on premises model

On premises Cisco IQ is not an afterthought. It is a major engineering program. CX Engineering is building packaging, application lifecycle management, upgrade automation, IAM enhancements, IQ Link (formerly cloud assist), deployment pipelines, and hypervisor support to make it viable. The model explicitly supports air gapped and assisted environments. Hyper-V and KVM support are part of the roadmap. Multi node support is part of the scaling path. Upgrade bundles, image signing, and artifact standardization are treated as core engineering concerns.

Cisco IQ and support transformation

Cisco IQ is the place where support data, support workflows, and support AI begin to converge. AI Assistant for Support capabilities are being exposed as MCP tools for Cisco IQ integration. Free text assistant features reduce dependence on canned questions. Fast track case management reduces context switching to separate support case systems. Troubleshooting sub agents and AI assistant provisioning set up Cisco IQ to become a working surface for support engineers and customers.

AI Assistant scale signal

The Cisco IQ integration extends existing AI Assistant for Support capabilities to a base that already serves more than 290,000 users. The added Cisco IQ channel is expected to drive approximately 20,000 to 25,000 additional TAC frontline call deflections per quarter.

Cisco IQ and professional services transformation

Cisco IQ is also becoming a runtime for professional services enablement. The most visible example is AVF. Assessment framework work is another example. Future on premises and air gapped deployment support makes Cisco IQ relevant for highly regulated customers that still need advanced services automation and validation. This is how CX Engineering bridges support-style platform thinking with professional services execution needs.

Scale and reliability signals for Cisco IQ
Metric or capability	Signal
Multi region IAM	EMEA and APJC regional support enabled
Performance testing	SaaS and on premises tested across connector, UI, APIs, and ingestion flows
NOC operations	24x7 operations for platform and IQ environments
Availability dashboards	Internal and external status visibility being built
CI/CD speed	SaaS deployment time reduced by about 60 percent through parallelized scanning and runner scaling
Unified release	Platform and app teams are being onboarded to unified release and test processes
Why Cisco IQ is the center of gravity for CX Engineering

Cisco IQ is the clearest expression of CX Engineering's operating model. It uses shared foundations. It hosts customer and internal applications. It spans support and professional services. It supports software as a service and on premises deployment. It is the staging ground for assistant, agent, and assessment models. It is where platform reuse becomes economically meaningful.

CXTM (CX Test Automation Manager)

CX Test Automation Manager (CXTM) is an established validation framework for Cisco network equipment. It supports different scales of testing and delivery. For onboarding purposes, CXTM represents the mature operational backbone for a large portion of professional services validation automation. It is the current generation capability that AVF is meant to absorb and modernize.

Cross-domain connections -- CXTM Built by: Rosilina Varughese under Richard Froom (CX Engineering). Richard Froom also leads SaC tooling engineering (CAF, NaC API, SaC AI Assistant). Product direction owned by: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. Enables: CAIT (Cisco PS Subscription) and SVS (Cisco PS Transactional). Transitioning to: AVF on Cisco IQ (GA Q4 FY26). Transacted via: Cisco PS Subscription (CAIT) and Cisco PS Transactional (SVS). Delivered by: Wes Moss org (CX Centers / Americas). [See service-portfolio.md, cx-pm-and-product-strategy.md, cx-org-structure.md]

CXTM architecture
Dimension	Current characterization
Architecture style	Microservices architecture
Integration model	REST API based integration
Orchestration	Explicit integration with tools such as Jenkins
Development model	Supports low code and pro code workflows
Automation basis	Uses open source automation frameworks
Workflow fit	NetDevOps style test development and execution

The microservices architecture means CXTM is modular rather than monolithic. REST APIs make it easier to integrate with orchestration systems and adjacent delivery workflows. Jenkins integration confirms CXTM is pipeline compatible, not just an interactive tool. Low code and pro code support matters because many validation engineers are not full time software developers. Open source automation framework usage lowers the barrier to reusing community standard automation patterns.

CXTM productivity positioning

CXTM accelerates NetDevOps style testing workflows. It makes test development and execution easier for engineers with limited software expertise. It enables sharing of reusable test assets and integrates with delivery pipelines. It drives both cost savings and cycle time reduction. It is therefore not just a lab tool. It is a delivery productivity platform.

CXTM operating scale
CXTM scale metric	Stated level	Why it matters
Active projects annually	2,600 plus	Indicates broad deployment across delivery work
Distinct test cases	40,000 plus	Large library and accumulated intellectual capital
Customers	200 plus	Established customer adoption base
Automated test runs to date	700,000 plus	Significant execution maturity
Curated reusable test cases	900 plus	Reuse is already institutionalized

Technology coverage examples for reusable test cases include IOS XR, NX-OS, Application Centric Infrastructure (ACI), and Software Defined Wide Area Network (SD-WAN). Additional domains are implied but not exhaustively enumerated in the source set.

CXTM and AI enablement

CXTM already includes active AI capability. Source material refers to AI code suggestions and a CoPilot inside CXTM. AI augmentation in validation tooling is therefore not purely future tense. The next step is convergence and scale inside a broader Cisco IQ model.

CXTM and business value
AI driven test plan generation in closed beta reduced test creation time by about 50 percent.
The system handles around 120 test plan creations per quarter.
Each test plan historically took about two weeks.
The team projected about 3,600 engineering hours saved per quarter.
That directly supports scalability and margin protection across a reported 110 million dollar business with approximately 50 percent margin.

Faster validation planning means faster customer validation cycles. Automated requirement to test case mapping improves auditability. Engineers spend less time on repetitive documentation. Customers get faster validation results and better day-one documentation.

CXTM to AVF transition context

CXTM is not being discarded because it lacks value. It is being used as a source of proven assets and workflows for AVF. Current corpus linkage shows CXTM as an established run-the-business path. AVF on Cisco IQ is the strategic convergence path. The Q3 target for AVF referenced the app becoming visible in Cisco IQ on premises with about 60 percent parity of CXTM and related test automation framework capability. This signals phased convergence rather than a big bang rewrite.

Engineering work on the CXTM to AVF transition is led by Richard Froom's team, with Rosilina Varughese specifically identified as a contributor.

For new leaders: if a customer or delivery team already depends on validation automation today, CXTM is part of the answer. If the discussion is about long term platform convergence, entitlement aware app delivery, or Cisco IQ based future state, AVF is the answer. Both matter at the same time during the transition period.

AVF (Automated Validation Framework)

Automated Validation Framework (AVF) is the strategic successor capability for Cisco CX test and validation automation on Cisco IQ. It is described publicly in the Solution Validation Service material as an AI enabled test solution. Internally, it is being developed as the umbrella under which existing validation tools and assets are consolidated.

Cross-domain connections -- AVF (Automated Validation Framework) Built by: Rosilina Varughese under Richard Froom (CX Engineering). Richard Froom also leads SaC tooling engineering (CAF, NaC API, SaC AI Assistant). Product direction owned by: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. Enables: SVS and CAIT (and C&R). Transacted via: Cisco PS Transactional (SVS) and Cisco PS Subscription (CAIT). Delivered by: Wes Moss org (CX Centers / Americas). Runs on: Cisco IQ (Data Fabric integration, Polarity UI target; GA Q4 FY26). Predecessor: CXTM (transitioning to AVF). [See service-portfolio.md -> AVF section, cisco-iq-platform.md, cx-pm-and-product-strategy.md]

What AVF is trying to consolidate
Legacy or existing source stream	AVF role
CXTM	Reuse established workflows, assets, and engineering scale
CXTAF [expansion not confirmed in source set]	Parity and unification target
QS and related existing tools	Consolidation under AVF umbrella
Why AVF exists
To improve reuse and efficiency.
To reduce fragmentation across validation tools.
To move validation automation onto the strategic Cisco IQ platform.
To make professional services applications fit the same app platform and entitlement model as other Cisco IQ capabilities.
AVF in the offer context

AVF is a core enabling technology for SVS and other test and validation motions. It is also relevant to CAIT and Compliance and Remediation (C&R) workflows. As a result, AVF is not just an engineering refactor. It is a business enablement platform for revenue generating professional services offers.

AVF runtime model

The user-verified canonical mapping states that AVF runs as an application on Cisco IQ. It can be consumed by customer personas and or Cisco delivery engineer personas. Available capabilities depend on entitlement context and the associated service engagement. This is a major shift from a tool-centric model to an application platform model.

AVF transition milestones currently visible
Milestone signal	Interpretation
AVF app visible in Cisco IQ On Prem	The convergence is tangible, not conceptual
About 60 percent parity of CXTM and TAF targeted in near term	Feature convergence is partial and phased
Dependencies include Data Fabric, SRE, Connector, UI, and Cisco IQ	AVF depends on shared platform maturity
Testing strategy and automation called out explicitly	AVF quality bar is high because it is business critical
Cisco Live content and EFT support mentioned	Customer and field visibility are part of the roadmap
AVF Q4 FY26 milestones and financial case
Area	Q4 FY26 commitment
On-prem milestone	Cisco IQ on-prem EFT for internal Cisco users by July 24, 2026
SaaS milestone	SaaS deferred to Q1 FY27
Q4 scope	75% CX Test Automation Manager (CXTM) and TAF feature parity, Test Execution Engine (TEE), proactive derisking EFT for up to 10 customers, hyperscaler and SONiC support, CXTM Quicksilver Integration general availability, CXTM run-the-business and Compliance and Remediation (C&R) migration work
Reduced or deferred in Q4	Partial Data Fabric integration, limited device set, single-node scaling, limited parallel sessions
Forward roadmap	SaaS general availability in Q1 FY27, on-prem general availability in Q2 FY27, tethered general availability in Q2 FY27, 95% feature parity, autonomous agentic framework general availability

The financial case attached to AVF is explicit and large. The three-year impact is $316.9 million, rounded to $317 million: $55.7 million from Signature upsell annual contract value (ACV), $211.8 million from professional services pull-through ACV, and $49.4 million from margin improvement. The related Test and Validation (T&V) pipeline is $164 million, with $86 million already in commit or most-likely stages.

AVF and the Cisco IQ Assessment Framework

AVF should be understood together with the Cisco IQ Assessment Framework, which was finalized in Q2. That framework aims to unify how assessments are built, delivered, and tracked across engineering, product management, field, centers, partners, and customers. It defines entities and relationships, data models and API specifications, conceptual architecture, and common capabilities and dependencies. It also sets the stage for an agentic approach.

Representative agentic pattern inside the assessment framework: inventory agent, platform review agent, operating system version review agent, license review agent, policy review agent, technology specific review agent, performance management agent, fault management agent, capacity and scalability management agent, configuration management agent, security management agent, recommendation agent, and report generation flow. The design principle is deterministic first, with AI interpretation layered on top.

Validation and assessment use cases need trust. Engineers and customers need auditability. AI interpretation can add speed and usability, but deterministic logic still anchors correctness. This is a reliable shorthand for how CX Engineering is industrializing AI in high consequence service workflows.

AVF and SVS

The public SVS description explicitly mentions AVF as part of the toolset. AVF is therefore already part of the offer value proposition, not just an internal engineering roadmap item. For customers, the value is faster and more reliable pre production validation. For delivery teams, the value is reusable automation and lab based execution.

AVF and CAIT

CAIT is a subscription test and validation offer transacted through Cisco Professional Services Subscription (formerly Lifecycle Services / LCS). AVF's Cisco IQ app model fits CAIT well because subscription style services benefit from reusable, entitlement aware, multi use application capabilities. This makes AVF relevant to both project based and recurring service motions.

Current unknowns to note
The exact generally available date for full AVF parity is [TBD].
The exact final functional boundary between AVF, assessments, and remaining CXTM specific paths is [TBD].
The exact expansion of CXTAF is not confirmed in the source set.
SaC (Services as Code) Tooling: AI Assistant, CAF, and NaC API

Services as Code (SaC) is a CX service model that applies software development and DevOps methods to network operations and delivery. It is explicitly positioned as part of Cisco Professional Services Subscription (formerly Lifecycle Services / LCS), making it a canonical example of how CXPM defines a professional services offer and CX Engineering builds the enabling tooling.

User-verified context identifies Greg Leider as the CXPM product management lead for SaC. User-verified context also identifies CX Engineering tool development under Richard Froom's leadership, with explicit contribution callouts for Thomas Dominic and Chandini Goli.

The current toolchain model is explicit: CAF (Common Automation Framework) provides the execution and CI/CD environment, NaC API provides the programmable control plane over desired-state repositories, and the SaC AI Assistant adds an AI interaction layer on top of those workflows.

SaC value proposition
Define desired infrastructure state as software.
Automate provisioning, configuration, testing, and deployment.
Version changes in repositories.
Reduce manual effort and operating risk.
Improve consistency, repeatability, and time to market.
Support scale across architectures such as ACI, NDFC, Meraki, Unified Branch, SD-WAN, ISE, and Catalyst Center.
SaC toolchain relationship model
Tool	Role in the stack	Why it matters
SaC AI Assistant	AI interaction layer	Helps users ask questions, generate configs, validate syntax, and troubleshoot against repository backed automation contexts
Common Automation Framework (CAF)	Execution and CI/CD environment	Provides the runtime, pipelines, runner support, and deployment mechanics for Services as Code workflows
NaC API	Programmatic configuration control plane	Exposes desired state repository content through REST and GraphQL interfaces for other systems
SaC AI Assistant

The SaC AI Assistant assists Cisco DevOps and SaC users with repository-connected workflows. It supports how-to questions, configuration analysis, configuration generation, syntax validation, and troubleshooting. It integrates with source control repositories including internal GitHub, GitHub Cloud, and GitLab paths, and has a Visual Studio Code integration path.

It is not a standalone product. It is a productivity layer on top of existing automation and repository workflows. That is the right mental model for most CX Engineering AI assistants: they sit inside work rather than replacing the work domain.

Cross-domain connections -- SaC AI Assistant Built by: Thomas Dominic and Chandini Goli under Richard Froom (CX Engineering). Product direction owned by: Greg Leider (CXPM SaC). Enables: SaC offer (AI-assisted interaction over SaC workflows; MCP-based; VS Code integration). Transacted via: Cisco PS Subscription. Delivered by: theater PS teams. Runs on: Cisco IQ on-prem. [See service-portfolio.md -> SaC section, cisco-iq-platform.md, cx-pm-and-product-strategy.md]

Current expansion signals:

Q2 delivery expanded automated documentation ingestion.
Minimum viable support was added for Catalyst Center and Meraki architectures.
Q3 commitments included customer premise deployment, ISE and Unified Branch expansion, and NAC validate integration for real time configuration validation with remediation guidance.

Deployment modes include connected enterprise or Cisco network based usage and customer premise deployment with customer provided large language model support. OpenAI API compatible model compatibility is part of the customer premise plan. This matters for data sovereignty and regulated environments.

Common Automation Framework (CAF)

CAF is the framework for running Services as Code in customer environments. It applies infrastructure as code patterns to network automation workflows and is GitLab and GitLab Runner centric in its CI/CD model.

Cross-domain connections -- CAF (Common Automation Framework) Built by: Thomas Dominic and Chandini Goli under Richard Froom (CX Engineering). Product direction owned by: Greg Leider (CXPM SaC lead under Milton Hilliard). Enables: SaC offer. Transacted via: Cisco PS Subscription. Delivered by: theater PS teams (Americas/EMEA/APJC). Runs on: Cisco IQ on-prem (OVA deployment, air-gapped support). Components: GitLab Runner, OpenTofu, NaC API, OneTouch. [See service-portfolio.md -> SaC/CAF section, cisco-iq-platform.md]

Core components:

CAF component	Role
GitLab repositories and pipelines	Source control and CI/CD execution backbone
GitLab Runner	Execution plane for pipeline jobs
MinIO	Runner caching and object storage support
RADKit	Toolkit integration point
Hardened NAC image	Includes CXTA and CXTM integration libraries
OpenTofu	Infrastructure as code integration
Traefik	Reverse proxy and load balancing
Built in docs hosting	Documentation exposure for Netascode and CAF content

Deployment and operating modes:

Mode	What it means
OneTouch	Preferred and faster path, using a preconfigured Open Virtual Appliance
Standard	Base virtual machine plus component setup
Air gapped	Supported for restricted customer environments
Non air gapped	Supported for connected environments
VMware ESXi 7.0.3 plus	Explicit hypervisor support signal

Q2 delivered enhancements included intellectual capital protection for partner delivery, drift detection, NaC API integration, and OneTouch air gapped deployment. Business value of those enhancements: partners can deploy SaC validation tools without exposing Cisco intellectual property; drift detection enables proactive mismatch detection; air gapped deployment time was reduced by about 80 percent; government and financial sector environments become more feasible targets; partner ecosystem scalability improves.

Q3 expansion signals included Amazon Web Services cloud support through Amazon Machine Image publication, SD-WAN integration, OVA to AMI conversion workflows, and validation rules and data models for SD-WAN.

NaC API

NaC API is a RESTful and GraphQL service for interacting with Network as Code data sources. It is designed around Git backed YAML desired state repositories and supports create, read, merge, replace, and delete style operations. It is intended to be consumed by workflow engines, service catalogs, chatbots, and other automation systems. It is packaged as a container image.

NaC API is the programmable control plane between human or application consumers and desired state configuration repositories. It lets CX Engineering avoid hard wiring automation logic into every user facing tool, and it supports integration with assistants and orchestration layers.

Cross-domain connections -- NaC API (Network as Code API) Built by: Thomas Dominic and Chandini Goli under Richard Froom (CX Engineering). Product direction owned by: Greg Leider (CXPM SaC). Enables: SaC offer (RESTful/ GraphQL interface to desired-state Git repos). Transacted via: Cisco PS Subscription. Delivered by: theater PS teams. Runs on: Cisco IQ on-prem path. [See service-portfolio.md -> SaC section, cisco-iq-platform.md]

Organizational note: architecture ownership transitioned from CX Delivery to CX Engineering, formalizing long term engineering ownership, feature evolution, and change control inside CXE.

Governance note: standalone CSDL compliance for NaC API is a Q3 target, which enables deployment without piggybacking on other product certifications.

SaC and Cisco IQ

The curated source set links CAF, NaC API, and the SaC AI Assistant into broader Cisco IQ trajectories. That does not mean every SaC tool is already a Cisco IQ application. It means the architectural direction is toward reuse of common platform services and alignment to Cisco IQ deployment and service models. The customer premise SaC AI Assistant plan makes this especially visible.

SaC and the business chain
Element	SaC mapping
Offer family	Professional Services
Transaction vehicle	Cisco Professional Services Subscription (formerly Lifecycle Services / LCS)
Offer example	Services as Code (SaC)
CXPM lead	Greg Leider
CX Engineering build layer	CAF, SaC AI Assistant, NaC API
Engineering contributors	Thomas Dominic and Chandini Goli under Richard Froom leadership
Delivery usage	Field and delivery engineers run the frameworks and workflows in customer environments
Customer outcome	Faster, more repeatable, lower risk automation driven delivery
SaC enablement and GTM
Seller enablement assets are available through SalesConnect.
A Return on Investment (ROI) calculator is available for the offer.
dCloud demo environments are available for hands on testing by region.
Named customer proof points called out in source material include Intesa Sanpaolo, Workday, and Swisscom.
Additional readiness assets include seller guides, value decks, proposal templates, frequently asked questions, discovery surveys, and training paths.

SaC is one of the clearest proofs that CX Engineering is building monetizable delivery enablement, not just internal productivity tools. The toolchain is directly attached to an offer, supports connected and air gapped environments, and shows how AI, APIs, and runtime frameworks combine into a service operating model.

SaC Q4 FY26 execution milestones
Milestone	Q4 FY26 commitment
CAF migration to Cisco IQ Virtual Appliance	Committed by July 17, 2026, including GitLab CE and runners, NaC API, NAC container, CXTA container, VS Code Server, and Splunk integration
ISE as Code on CAF	Committed by July 17, 2026, driven by Walmart, Ford, and Cox demand
Standalone nac-api delivery	Priority for direct customer delivery in Q4
Next-generation SaC AI Assistant	Priority Q4 execution item
Out of scope	Data model development

These Q4 milestones sharpen the role split in the T&V and SaC portfolio. Greg Leider owns SaC product direction, Patrick Pless owns T&V, and both report to Milton Hilliard.

AFM (Automated Fault Management)

Automated Fault Management (AFM) is a proactive service focused on detection of syslog based faults on customer network devices. It provides near real time alerting, remediation guidance, and automatic diagnostic data capture when events happen. It can automatically create a case or service request routed to the appropriate Cisco support team. It exposes APIs that can integrate into customer workflows.

Cross-domain connections -- AFM (Automated Fault Management) Commercial vehicle: Cisco PS Subscription (formerly LCS; renamed Dec 14 2025). CXPM owner: [TBD -- limited documentation in available sources]. CXE tool: AFM (syslog-based proactive fault detection; RTB/sustenance mode). Delivery org: [TBD -- theater PS teams]. Note: AFM is in run-the-business/sustenance mode; limited new investment. [See service-portfolio.md -> AFM section, cx-pm-and-product-strategy.md]

What AFM does for customers
Customer problem	AFM response
Hard to detect relevant faults quickly	Proactive syslog event detection
Troubleshooting takes too long	Automatic data capture and remediation guidance
Case creation is manual	Automated case or service request creation
Event visibility is fragmented	Centralized view of faults, alerts, and metrics
Portfolio placement

AFM is associated with Cisco Professional Services Subscription (formerly Lifecycle Services / LCS) in the current canonical model. Historical artifacts may still mention BCS (Business Critical Services). For onboarding purposes, that should be interpreted as legacy-compatible wording: BCS has been retired and fully replaced by LCS, now rebranded as Cisco Professional Services Subscription as of December 14, 2025.

Lifecycle status

AFM is currently in run-the-business or sustainment mode. Continued support includes incident resolution, delivery support, feasibility requests, new deployments and demos, bug and vulnerability fixes, and periodic intellectual capital or signature database improvements. There is no current commitment for net new feature enhancement in the existing AFM application. Strategic forward investment is described as shifting toward future CVI and AI initiatives that may supersede current AFM tooling in a later horizon.

AFM remains operationally important and still supports customers and delivery work, but it is not the leading edge growth platform inside CX Engineering. It belongs in the portfolio as an active sustainment responsibility and a historical bridge to future proactive intelligence capabilities.

AFM also demonstrates that CX Engineering owns not only new platform creation -- it also owns legacy and run-the-business responsibilities that still matter to customers. This is important for understanding capacity allocation and why some engineering resources are not purely greenfield.

Other Important CX Engineering Capabilities
Support AI and workflow capabilities
Capability	Visible business effect
AI Assistant for Support	More support interactions assisted by AI, channel integration into Cisco IQ, faster case workflow execution
AI Assistant for TAC Engineers	95 percent of cases touched by AI, improved case handling consistency, future Cisco IQ troubleshooting foundation
Sentiment prediction and frustration alerts	Earlier signal on risky customer interactions
In product support experiences	170,000 unique users and more than 200,000 guided interactions through cDAP
Webex Contact Center AI agent	Automated case creation, channel modernization, language expansion path
AI Assistant for TAC Engineers Q4 FY26 committed scope

Q4 FY26 expands AI Assistant for TAC Engineers from a guidance layer into a broader execution surface for case work.

Committed addition	Q4 FY26 value	KPI or target
File-based troubleshooting	File upload and analysis inside assistant conversations	Improves context capture in live troubleshooting
One-click case closure	Customer-initiated case closure across channels	At least 40 percent of all case closures, up from 15 percent
Reusable prompt libraries	Saved and shareable prompts to standardize troubleshooting best practices	60 percent acceptance rate for AI recommendations, 50 percent of prompts using the library by end of Q4
Conversation sharing	Secure conversation sharing for handoffs and escalations	Faster engineer-to-engineer transfer quality
Auto-routing in Quicker	Chat Assistant defaults to Auto mode and selects the right product-specific assistant from case metadata	Lower routing friction in frontline workflows
AI-generated email workflows	Tech-specific email recommendations for TAC engineers	Better consistency in customer follow-up

Overall TAC engineer targets for the quarter are a 5 percent reduction in median case time, a 40 percent one-click closure rate, and a 60 percent acceptance rate for AI recommendations.

Manager Assistant Q4 FY26 committed scope

The Manager Assistant integrates into TAC Manager Hub (Quicker) in Q4 FY26 as the management surface for AI-assisted case oversight.

Capability	Manager value
Today's View	AI-powered priority view surfacing at-risk cases, escalations, backlog hotspots, workload availability, and rationale with drilldowns
AI-summarized notification digests	Medium and Low criticality notifications are bundled with AI summaries, while High criticality notifications bypass the digest
Customer Sentiment Analytics	Combines TAC engineer sentiment with CX AI Sentiment Agent signals at team, case, and customer level to support escalation reduction and renewals context
AI-driven notification management	Intelligent prioritization and notification handling inside Manager Hub

The committed operating targets are 1 hour saved per TAC manager per week, approximately 2,000 hours per month across TAC, and 40 percent weekly adoption. Broader TDI-driven Today's View prioritization and expanded AI notification digest capabilities remain dependency constrained and are blocked for Q1 FY27.

Professional services and field enablement capabilities
Capability	Visible business effect
Migration Automation	AI assisted configuration conversion and discovery for brownfield environments
Script Manager	Field script execution, logging, artifacts, AI driven insights
LLM Proxy	Common interface for app to LLM connectivity, certificates, rate limiting, mTLS, customer provided model support
Scheduler	Multi tenant scheduling service for applications
Workflow Engine	Common scalable workflow execution in on premises contexts
Delivery Intelligence	Better staffing and demand forecasting for professional services
Documentation Automation	Faster and more standardized delivery documents
Method of Procedure (MOP) automation	Automated MOP generation and digital delivery workflow integration
Digitized Delivery Q4 FY26 scope and agentic program

Digitized Delivery (DD) is a Q4 FY26 professional services engineering program focused on document automation, digital requirements gathering, and agentic workflows for delivery teams. The current Q4 metrics are 7 customers supported and approximately $384 million of directly enabled pipeline. The operating targets are 80% faster project setup, 90% automated documentation, and 50% lower Method of Procedure (MOP) effort.

DD component	Q4 FY26 committed scope
Digital Requirements Gathering (DRG)	Non-API bulk import, robust logging and monitoring, parallel questionnaire editing, AI-assisted autofill, customer-specific insights, Salesforce ingestion
Digital Document Automation (DDA)	General availability already released; Q4 adds bidirectional SCDP sync, conflict-aware rendering, AI-driven template updates, offline Git-based editing, and requirements categorization
Digital Document Sharing (DDS)	Customer access tracking by June 30, 2026

The Schema-Driven Web-Based Interface remains out of Q4 scope and is planned for Q1 FY27. DD is also the most visible delivery wrapper for the broader CX Agentic AI Workforce, which prioritizes the PS Orchestrator, Research Agent, and Communication Agent stack in Q4.

Research Agent and agentic infrastructure

Research Agent is the first committed agent in this stack. Prototype and beta timing is May 15, 2026, with production go-live targeted for July 24, 2026. The claims attached to the program are 15 hours saved per project, 60% less research effort, and about $80 million in annual pipeline impact.

Agentic component	Q4 FY26 role
MCP gateway	Live governed data-source access layer
Orchestrator	Sequential and parallel workflow control, human review gates, agent registry, and durable Temporal workflows
Data Framework	Data discovery, connectors, provenance, PII scrubbing, data sovereignty, audit logging, multimodal input, and schema registry
Migration Automation Q4 FY26 scope

Migration Automation in Q4 FY26 is committed only for Cisco IQ on-prem. SaaS integration is not committed in Q4.

Area	Q4 FY26 commitment
End-to-end workflow	Discovery, config conversion, execution, service validation, topology visualization, migration readiness assessment and planning, Cisco IQ on-prem onboarding
New tracks	Arista to NX-OS, JunOS to IOS XR, NX-OS to IOS XE, IOS XE to NX-OS, Forescout to ISE
Scale target	Up to 10,000 devices per customer, about 300 users, and up to 25 customers
LLM support	Large language model based IC creation and customization
Dependencies by June 15, 2026	Object storage, file upload, and Cisco IQ onboarding support
Headcount	13.1 total: 5.1 red and development, 4 blue and test, 1 blue and adoption

Forward roadmap tracks that are visible but not committed in Q4 include Any to IOS XR, Any to IOS XE, Any to SDA, Any to Meraki, ACI Upgrade, ASA to FTD, third-party to Cisco Secure Access or Firewall, and vEdge to cEdge.

Delivery Intelligence Q4 FY26 scope

Delivery Intelligence (DI) in Q4 FY26 covers demand forecasting, supply matching, dynamic resource management, contextual awareness, contract change insights, document processing, project insights, dCRD integration, and automation of 96 PMO prompts. The target is a 20% margin run-rate improvement in six months and 25% to 30% by the end of FY27.

Release date	Committed items
June 7, 2026	CCW statement of work ingestion, Webex schedule variance notifications, and renewal-risk model for the CX AI Assistant
August 9, 2026	Larger follow-on release across the broader DI scope

The renewal-risk model is specifically framed as a traceable Professional Services Delivery Renewal Risk model, enabling CX AI Assistant consumption by June 15, 2026.

Health Checks Q4 FY26 scope and business cases

Health Checks in Q4 FY26 focus on critical professional services and customer success priorities until Cisco IQ is ready for broader PS and CS use. All professional services audits are expected to migrate over time to Cisco IQ Assessments.

Program	Q4 FY26 scope	Business case
PS Webex Health Assessment	Standardized automated framework using Webex cloud APIs and collaboration analytics, with health and security recommendations	Supports $80 million ARR Collaboration professional services subscription business, 70% level-of-effort reduction, about $10,000 savings per engagement
CS Secure Workload Health Check	Secure Workload posture and adoption review using APIs, licensing data, SLIC IC rules, and report templates	$61.17 million ARR, 161 renewals over the next 6 quarters, $24 million ATR renewal value
SP Network Resiliency Assessment (SP-NRA) MVP+1	Q4 emphasis on PDF and Word reporting enhancements	$365 million ACV renewal, more than $2 billion product pull-through, $2.6 million annual direct revenue
Quantum-Safe Professional Services

Quantum-Safe Professional Services is a new Q4 FY26 EFT program that offers a lifecycle model for quantum-safe transformation: readiness, assessment, strategy, execution, and ongoing monitoring.

Q4 FY26 EFT capability	Scope
Quantum-Safe Network Infrastructure Assessment	Foundational readiness and infrastructure review
Quantum-Safe Network Communications Assessment	Live traffic detection of classical encryption protocols
Quantum-Safe Network Operations	Recommended configuration changes for quantum resistance

The Q4 EFT target is 5 customers and about 250 devices.

MOP Automation Q4 FY26 scope and architecture

MOP Automation in Q4 FY26 is a standalone on-prem internal-use application. It is not a Cisco IQ app in Q4, and Cisco IQ SaaS integration is targeted for Q1 FY27.

Q4 item	Commitment
NAC to CLI and API Translation Engine	Committed by July 10, 2026, with validated translation for IOS XE and IOS XR and an end-to-end validation portal
Multi-format input support	NAC YAML, CLI, API, and template inputs
Schema-driven editor	Template and building-block editor for delivery teams

Pipeline architecture follows a multi-stage flow: Composition to Building Blocks to Templates to Parameters to Content to Multi-Format Output, including CLI, API, PDF, and Word. The supportive-deal business case is about $384 million across SAP, HSBC, Siemens, Bayer, CEN, TMO, and Vodafone Idea.

IQ Automation Environment, formerly DAE

The IQ Automation Environment is the renamed successor to the Distributed Automation Environment (DAE). In Q4 FY26 it carries several on-prem and delivery-enablement workstreams.

Component	Q4 FY26 scope
AI-enabled NSO Service Pack Lifecycle Management	50% development time reduction target, NSO service-pack reusability target rising from under 5% to 80%, standardized Jenkins pipelines, automated labs, AI-powered NSO package generation, downloadable laptop form factor
NSO package build architecture	Gap analysis agent, design agent using context graphs and closed-loop learning to retrieval-augmented generation (RAG), best-practice template corpus, human feedback loop
Script Manager enhancements	Field validation and user acceptance testing, local file storage, seed file management with extract transform load (ETL), and metrics
Fault Ingestion and Correlation	SNMP and syslog normalization, alarm definition processing, alarm state management, rule-based correlation, rsyslog and snmptrapd into Kafka, PostgreSQL 17, Redis 8.4, correlated-alarms Kafka output, field-lab validation across all three geos
Scheduler	Common recurring-task backend for Cisco IQ SaaS and on-prem, lifecycle CRUD, run-now, IAM alignment, scale benchmarking, CSDL certification

Cisco IQ SaaS integration for the IQ Automation Environment is targeted for Q1 FY27. The fault-ingestion stream carries a stated three-year CX services growth case of $70 million.

Cross-domain connections -- Delivery Intelligence Built by: Sastry Kuchimanchi org (CX Engineering). Provides: project insights, delivery forecasting, margin analysis. Enables: PS subscription delivery programs. CXPM owner: [TBD]. Runs on: Cisco IQ (Splunk-integrated). [See service-portfolio.md -> Delivery Intelligence section]

Cross-domain connections -- TDI (TAC Data Insights) Built by: Chris Dexter org (CX Engineering). Product direction owned by: Vikram Rao (CXPM Platform and Tools). Contains: Automation Finder (30% case automation target FY26) and AEM (Q4 FY26 event-driven fault resolution MVP). Delivered by: CX Centers / TAC (Buffy Ransom). Runs on: Cisco IQ. [See cisco-iq-platform.md, cx-pm-and-product-strategy.md, cx-org-structure.md]

TDI Q4 FY26 scope

TAC Data Insights (TDI) is a Q4 FY26 foundational initiative establishing a unified, governed data insights capability across TAC and enterprise data sources. It is built by the Chris Dexter organization with product direction from Vikram Rao. The architecture is explicitly agentic, using specialized agents for planning, data collection, analysis, customer context, and answer validation. It also supports Agent-to-Agent (A2A) protocol interfaces for platform machine access.

TDI component	Q4 FY26 role
TDI AI Core	Agentic execution layer with specialized agents for insight generation and validation
TDI Dataset Catalog	Dataset discovery application with Policy-Based Access Control (PBAC) enforcement
Generative Visualizations	Auto-generated charts that select the most effective visualization for each requested insight
PBAC	Core governance and privacy control for TDI data access

Two flagship Q4 FY26 use cases anchor the roadmap.

Use case	Q4 FY26 objective	KPI target
Automation Finder	Identifies and prioritizes TAC case patterns for full automation through Sherlock and Enola campaigns, supporting the FY26 goal to automate 30 percent of case resolutions	70 percent reduction in SME hours to discover one automation pattern, analysis of 100 percent of TAC cases, growth from 9 to 12 patterns per quarter to 18 to 24 patterns per quarter
Serviceability Gap Analysis	Analyzes TAC case data to find product serviceability weaknesses and quantify impact	70 percent reduction in SME hours to discover one serviceability gap, 100 percent TAC case analysis coverage, first ROI impact analysis by end of Q4 FY26
Platform and developer enablement capabilities
Capability	Why it matters
Polarity UI Framework	Common design system and component library across Cisco IQ apps
Polarity Agent and Generative UI	AI driven user experiences and report generation
Polarity automation testing	Shared UI quality enforcement
Unified end to end testing framework	Standardized quality gates across teams
API scanning and compliance tooling	Better standards conformance and developer experience
Application runtime with Dapr	Infrastructure abstraction and app bootstrapping for future Cisco IQ services