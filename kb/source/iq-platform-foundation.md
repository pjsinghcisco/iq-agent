Cisco IQ Platform
Exec Summary
Cisco IQ is Cisco Customer Experience (CX) Engineering's shared application and platform foundation for building, deploying, operating, and scaling CX business applications with a consistent security, data, and operations model.
The platform is designed to let application teams focus on business logic while reusing platform services for Identity and Access Management (IAM), Data Fabric, Artificial Intelligence (AI) Framework, messaging, secrets, notifications, observability, and lifecycle management.
Cisco IQ spans both Software as a Service (SaaS) and on-premises deployment models. The available material is strongest on the SaaS operating model, but it also shows an increasingly deliberate on-prem pattern, especially for Data Fabric and Cisco IQ Connector.
The core architectural pattern is opinionated and reusable: version-controlled app definitions, platform registration through Lifecycle Command Line Interface (CLI), automated build and deployment through GitHub Actions, orchestrated release management through CloudBees Continuous Delivery/Release Orchestration (CDRO) and ArgoCD, and runtime observability through Splunk Observability and Splunk Platform.
Data Fabric is one of the platform's most strategic differentiators. It standardizes data models, ingestion, storage, Extract, Transform, Load (ETL) orchestration, GraphQL consumption through Business API Query Service (BAQS), and increasingly event-driven processing patterns.
AI Framework is the second major strategic differentiator. It provides shared model serving, model registry, retrieval, training, experimentation, evaluation, and AI observability so application teams can build AI-assisted user experiences without each team inventing its own stack.
Cisco IQ is not just a developer platform. It is also the runtime for customer and delivery-facing applications such as Assets, Assessments, Ask AI, Troubleshooting, and administrative experiences that support Cisco Support and broader CX delivery motions.
The platform reached General Availability (GA) launch on April 24, 2026 for Cisco IQ Support Services, with capabilities spanning Basic, Standard, and Signature tiers. Inside CX Engineering, Cisco IQ and its related foundation work account for roughly 42 percent of total resourcing in the fiscal year 2026 operating view. Q4 FY26 priorities focus on On-Prem Air-Gapped GA, Partner Early Field Trial (EFT), Signature-tier capability expansion, and AI for TAC engineer and manager tooling.
Milton Hilliard framed the Q4 FY26 post-GA intent as a deliberate shift from what was needed to take Cisco IQ to GA toward delivering the expected financial growth from the platform capability. Key operational leaders around the GA motion include Smita Nambiar, Chris Dexter, and Ran Ilany, reflecting the combined roles of engineering operations, application engineering, and platform engineering.
Cisco IQ is not only a Support Services portal. It is also becoming the runtime for Professional Services applications such as the Automated Validation Framework (AVF), linking offer design, CX delivery, and engineering-built tooling into a common platform. AVF is the next-generation validation application for Professional Services, with explicit linkage to Solution Validation Services (SVS), Continuous Automation and Integration Testing (CAIT), and Compliance and Remediation (C&R).
The platform directly connects to CX offers. It is the runtime and enabling layer that allows CX Product Management (CXPM) to define experiences and offers while CX Engineering implements the capabilities that support those offers across support, assessments, troubleshooting, telemetry, and partner motions. Both functions are currently under a single leader: Bhaskar Jayakrishnan, SVP of CX Engineering and interim leader of CX Product Management.
This makes Cisco IQ a connective layer across the full Professional Services and Support Services chain: offer strategy, commercial transaction vehicle, delivery execution, engineering tooling, and platform experience all converge here. The current PS commercial vehicles are Cisco Professional Services Subscription (formerly Lifecycle Services / LCS) for subscription-based engagements and Cisco Professional Services Transactional (formerly AS-T/PS-T) for time-bound engagements.
The strongest explicit platform ownership signals point to CX Platform Core, Site Reliability Engineering (SRE), AZ-team, Common Services Group, Data Fabric engineering, and UI and UX teams, with more granular ownership visible in subteams such as Cortex, Joli, and Sonic. Shubha Pant anchors the AI engineering layer as VP, Data and AI/ML; Richard Froom leads on-prem, AVF, and hybrid-platform priority engagements.
Available source material confirms a mature shared-platform ambition, but several areas still show active evolution rather than complete end-state standardization, especially explicit canary or blue-green release patterns, some on-prem parity details, and some team ownership boundaries. These are marked [UNKNOWN] or [TBD] where required.

Cross-domain summary: Cisco IQ is the primary engineering subject of this file and the runtime hub connecting all CX offers, vehicles, and delivery chains documented in cx-engineering, service-portfolio, cx-pm-and-product-strategy, and cx-org-structure. See the per-entity connection blocks throughout this file for specific relationship traces.

What Is Cisco IQ
Platform definition

Cisco IQ is a unified hub that enables developers to independently and efficiently build and deploy applications while abstracting away infrastructure management and operational complexity. The platform is a scalable, flexible foundation for building and deploying Customer Experience (CX) applications. The material consistently frames Cisco IQ as a way to deliver business value faster by combining shared services, governance, and reusable architecture.

The audience is broader than software developers alone. Cisco IQ serves platform engineers, application teams, CX delivery and support use cases, and ultimately Cisco customers, partners, and Cisco internal users through the applications built on the platform.

Cisco IQ is not a single application. It is a combination of customer-facing experiences, shared platform services, and enabling runtime foundations that support both cloud and on-premises deployment models. Three reinforcing layers characterize the platform:

Layer	What it does	Evidence-backed examples
Experience layer	Surfaces customer and operator workflows	Assets, case management, troubleshooting, assessments, Ask AI
Shared platform layer	Provides common engineering capabilities used across apps	Identity, entitlements, notifications, application foundation, compliance controls
Connectivity and runtime layer	Connects on-prem and cloud environments and hosts applications	CX Connector, IQ Virtual Appliance (on-prem OVA form factor), IQ Link (cloud connectivity for tethered mode), Data Fabric-connected ingestion

The platform mission is two-sided. Externally, Cisco IQ gives customers, partners, and delivery teams a common experience surface for lifecycle insights, support interactions, and digital service workflows. Internally, it gives CX Engineering a common platform on which multiple teams can build reusable capabilities instead of maintaining isolated tools and portals.

Cisco IQ -- Cross-domain connections: Engineering owners: Bhaskar Jayakrishnan (executive), Chris Dexter (applications/data), Ran Ilany (platform infra), Shubha Pant (AI/ML). Product direction: Vikram Rao and Hanan Bercu (CXPM). Runtime for: AVF (T&V), SaC AI Assistant (SaC), TAC AI / Cisco AI Assistant (Support), CX Assistant for Renewals and Adoption. Entitlement surface for: Cisco Support Basic, Standard, and Signature tiers. GA: IQ SaaS and IQ Link beginning of Q4 FY26; IQ Virtual Appliance (air-gapped) Q1 FY27; IQ Virtual Appliance (tethered) Q2 FY27 (~42% FY26 CXE resourcing). Three deployment modalities: IQ SaaS (cloud), IQ Virtual Appliance (air-gapped), IQ Virtual Appliance (tethered). IQ Link (formerly IQ Cloud Assist) is an add-on to IQ SaaS providing on-premises connectivity via the IQ Connector. [See cx-engineering.md -> CX Engineering org section; service-portfolio.md -> Cisco Support and PS offer sections; cx-pm-and-product-strategy.md -> CXPM leadership section]

GA Supported Product Families (via Cisco IQ)

Cisco IQ supports telemetry ingestion from three connection paths:

1. Direct Device via IQ Link (IQ Virtual Appliance tethered mode): Networking (Routing, Switching, Wireless), Data Center Networking (NX-OS and ACI), Service Provider (Routers and Optical), Data Center Compute (UCS), Security (Firewalls, ISE), Collaboration (Room/Desk/Board endpoints), and any Cisco product with SNMP support.

2. Controllers via IQ Link (Catalyst Center managed): Switches, Industrial Ethernet, Routers, Industrial Routers, and Catalyst Wireless (Controllers and Access Points).

3. Cloud Controllers (no IQ Link required): These platforms connect directly to Cisco IQ SaaS without an on-premises appliance:

Cloud Controller	Scope
Meraki Dashboard	MS Switches, MX Security and SD-WAN, MR Wireless, MT Sensors, MV Cameras
Intersight: ACI	Nexus 9K, APIC
Intersight: Compute	UCS B, C, X Series; Fabric Interconnects
Webex Control Hub	Room, Desk, and Board endpoints
Catalyst SD-WAN Manager	ISR (1K, 4K), ASR1K, 8K Edge, 8K Secure; Industrial Routers: 1K, 8K
Why the platform exists
Application teams need common services instead of repeatedly rebuilding security, deployment, and data capabilities.
CX needs a consistent operating model across many product and service experiences.
Cisco IQ reduces time to business value by moving shared concerns into a central platform layer.
The platform creates governance leverage: it standardizes how applications are onboarded, how identities and entitlements are enforced, how data models are defined and exposed, and how applications are monitored and released.
Strategic platform objectives
Objective	What it means in practice	Why it matters
Faster time to value	Shared services for data, AI, auth, notifications, and observability	Teams spend more effort on business logic and less on plumbing
Standardization and governance	Common IAM, platform registration, deployment, and API patterns	Better compliance, lower operational drift, easier reviews
Collaboration by design	Reusable services and APIs intended for cross-team consumption	Platform investments compound across many CX apps
Multi-environment delivery	Support for dev, nprd, prod, and selected sandbox flows	Clear path from experimentation to enterprise release
SaaS and on-prem reach	Shared architecture with differentiated deployment patterns	Supports Cisco Support SaaS experience and air-gapped or on-prem requirements
Cisco IQ in the CX operating model

The platform sits under Cisco Customer Experience (CX), not under Cisco's separate product and business entities organization. The CX vision is a world in which every interaction with Cisco is personalized, proactive, and predictive. Cisco IQ is one of the main engineering mechanisms used to operationalize that vision. CX Engineering translates that vision into software by building Cisco IQ with predictive AI, generative AI, and agentic AI to drive customer success.

Within CX, the verified operating model is that CX Product Management (CXPM) defines offers and CX Engineering builds the tools, platforms, and applications that support those offers. Cisco IQ is therefore the runtime surface where that division of labor becomes visible.

Bhaskar Jayakrishnan, SVP, CX Engineering, leads the organization that builds and operates Cisco IQ. Bhaskar is also interim leader of CX Product Management, giving him accountability across both the offer definition and the engineering delivery sides.

Bhaskar Jayakrishnan -- Cross-domain connections: Connects to: all CXPM leaders (Surbhi Kaul, Vikram Rao, Evan Parthenis, Dan McQuade, Hanan Bercu, Mike Wey) and all CXE leaders (Chris Dexter, Ran Ilany, Shubha Pant, Richard Froom). Executive owner of Cisco IQ (SaaS and IQ Link GA beginning of Q4 FY26; IQ Virtual Appliance (air-gapped) GA Q1 FY27; IQ Virtual Appliance (tethered) GA Q2 FY27; ~42% FY26 CXE resourcing). Delivery counterparts: Buffy Ransom (CX Centers), Eric Knipp (Americas), Adele Trombetta (EMEA), Jacqueline Guichelaar (APJC). Dual role: SVP CX Engineering + interim CXPM leader. Reports to: Liz Centoni (EVP/CCXO). [See cx-engineering.md -> Bhaskar Jayakrishnan section; cx-pm-and-product-strategy.md -> CXPM leadership]

Cisco IQ is not only a technology platform. It is also an execution layer for CX business strategy: it converts offer intent into working applications, provides reusable services for those applications, and lets CX Engineering support many offers with a smaller set of shared foundations.

The role of Cisco IQ in the operating model can be summarized as follows:

Operating-model layer	Cisco IQ role
CX strategy	Turns the personalized, proactive, predictive CX narrative into an executable platform model
CX Product Management	Provides the runtime destination for productized workflows and experiences defined by CXPM
CX Engineering	Supplies the shared application, data, AI, and deployment foundation that engineering teams reuse
Support Services	Hosts support-oriented experiences such as assets, cases, AI-assisted support, and assessments
Professional Services	Becomes the runtime for delivery tooling and applications such as AVF and related test-and-validation workflows

Liz Centoni -- Cross-domain connections: Reports to: Chuck Robbins (CEO). Peer of: Jeetu Patel (President/CPO). Leads: CX org spanning all delivery and enablement layers. Direct reports: Bhaskar Jayakrishnan (CXE + interim CXPM), Eric Knipp (Americas), Adele Trombetta (EMEA), Jacqueline Guichelaar (APJC), Buffy Ransom (CX Centers), Lavanya Gopalakrishnan (CS), Emma Carpenter (RRA), Carlos Pereira (Chief Architect). All CX offers, vehicles, and tools ultimately trace to Liz Centoni's org. [See cx-org-structure.md -> CX leadership section; cisco-company-overview.md -> executive org chart]

Quarterly business review material reinforces this positioning. The platform vision is described as robust infrastructure and shared services that enable rapid and consistent delivery of unified applications, both internal and external facing. The scale agenda includes onboarding more users and applications, simplifying adoption, enforcing Application Programming Interface (API)-first architecture, promoting reusable components, and delivering on-prem and SaaS parity by design.

The platform scope also clarifies Cisco IQ's role in Cisco's operating model. It is the layer through which service motions become digital experiences. Support-oriented capabilities such as case management and security insights surface alongside platform foundations such as identity and entitlements. Offer-linked applications are then added on top of the same runtime. That is why Cisco IQ should be understood as a platform with applications, not as a single standalone product.

Delivery models
Delivery model	What is confirmed	Implication
SaaS	Strongly documented across cxdocs and SRE guides	Primary operating model in available corpus
On-premises	Explicitly supported, especially for Cisco IQ apps, connector, and Data Fabric collaboration	Key for regulated, disconnected, or controlled customer environments
Air-gapped on-premises	Explicitly referenced in on-prem Data Fabric and QBR planning notes; On-Prem Air-Gapped GA is Q1 FY27	Privacy and data sovereignty are strategic drivers
Environments and regions
Environment	Purpose	AWS account ID	Regions
dev	Development and sandbox-style testing	361769598815	us-west-2
nprd	Staging and pre-production validation	713881804551	us-west-2, eu-central-1, ap-southeast-2
prod	Live operations	047719623103	us-west-2, eu-central-1, ap-southeast-2
sandbox	Personal development and experimentation	011528256890	us-west-2
Who uses Cisco IQ
User group	Primary usage pattern
Application developers	Build, register, deploy, and monitor applications
Platform engineers	Develop shared services, enforce standards, and operate release mechanisms
SRE teams	Run CI/CD, infrastructure, deployments, observability, and reliability operations
CX delivery engineers	Consume business applications such as assets, assessments, and troubleshooting flows
Customers and partners	Consume end-user experiences exposed by Cisco IQ applications
Core platform menu and experience framing

The documentation and Confluence corpus point to a platform user experience that includes:

Developer Studio for registered application visibility and deployment state.
Data and AI Lab for Data Fabric and AI Framework interaction.
Administration and identity workflows for account, user, and resource access.
Application access through shared CX Platform user interfaces and same-origin API access patterns.
Key platform characteristics
Characteristic	Description
Multi-tenant	Accounts, user groups, roles, and resource groups are tenant-aware
API-first	Platform services expose APIs, SDKs, schemas, and lifecycle registration patterns
GitOps-oriented	Deployment patterns rely on version control, CI/CD, ArgoCD, and CDRO
Service-account friendly	Programmatic access is built around service accounts and scoped credentials
Observability-enabled	Logs, metrics, and traces are expected parts of application operation
Reusable by design	Common services are intended to be consumed repeatedly by many app teams
What Cisco IQ is not
It is not only an infrastructure layer.
It is not only a front-end portal.
It is not only a data platform.
It is not only an AI framework.
It is a composed platform where those layers are intentionally connected.
Scale and investment context

The fiscal year 2026 engineering review shows that Cisco IQ is a major investment priority rather than a small incubated initiative. Resourcing is explicitly grouped into Cisco IQ SaaS and on-prem applications, Cisco IQ Connector, and Cisco IQ Foundation, together representing the largest concentration of engineering effort in the review. That scale explains why Cisco IQ carries such a wide brief: General Availability (GA) launch on April 24, 2026, migration off older dependencies, on-prem expansion, partner enablement, and AI integration all happen through the same platform program.

The positioning around Ran Ilany (SRE and platform infrastructure) and Chris Dexter (platform delivery and application engineering) reflects this breadth. Platform Infrastructure and Services is chartered to build a scalable and flexible foundation for applications, while Applications and Data Foundation owns the Technical Assistance Center (TAC) technology ecosystem, backend application stacks, and the data foundation that feeds those experiences.

Ran Ilany -- Cross-domain connections: Connects to: Cisco IQ platform foundation, Data Fabric, IAM/RBAC, AI Framework, SRE -> Cisco Support tiers (Basic/Standard/Signature post Apr 27 2026). Product counterpart: Hanan Bercu (Director PM, Cisco IQ Platform and Outshift/Lightspin under Bhaskar Jayakrishnan). Delivery counterpart: Buffy Ransom (CX Centers). Reports to: Bhaskar Jayakrishnan (SVP CX Engineering). [See cx-engineering.md -> Ran Ilany section; cx-pm-and-product-strategy.md -> Hanan Bercu section]

Chris Dexter -- Cross-domain connections: Connects to: TAC AI Assistant, Quicker/TAC Manager Hub, TDI, Automation Finder (support tooling) -> Cisco IQ (application runtime) -> CX Centers / TAC (Buffy Ransom). Product counterpart: Vikram Rao (VP CXPM Platform and Tools). Direct report leading TAC AI workflow: Koree Mires. Reports to: Bhaskar Jayakrishnan (SVP CX Engineering). [See cx-engineering.md -> Chris Dexter section; cx-pm-and-product-strategy.md -> Vikram Rao section]

Smita Nambiar -- Cross-domain connections: Connects to: Cisco IQ GA Readiness (Q4 FY26 presenter) -> all CXE sub-team delivery coordination. Product delivery PMO anchor. Reports to: Bhaskar Jayakrishnan. [See cx-engineering.md -> Smita Nambiar section; key-people-directory.md]

Milton Hilliard -- Cross-domain connections: Connects to: SaC offer (via Greg Leider) -> CAF/NaC API/SaC AI Assistant -> Cisco PS Subscription. Also anchors T&V thread (via Patrick Pless, who manages Mac Carr and Radha Shastri) -> SVS (PS Transactional) + CAIT (PS Subscription). Q4 FY26 post-GA narrative lead for Cisco IQ. Reports to: Surbhi Kaul (VP CXPM Offer and Services PM). [See cx-pm-and-product-strategy.md -> Milton Hilliard section; service-portfolio.md -> SaC and T&V offer sections]

Shubha Pant -- Cross-domain connections: Connects to: AI model/agent frameworks, A2A, MCP (AI incubation) -> Cisco IQ AI Framework -> CX Assistant for Renewals and Adoption (Lavanya Gopalakrishnan / CS) + RRA AI tools (Emma Carpenter). Product counterpart: Vikram Rao (VP CXPM Platform and Tools). Team includes Ram Jayaram (Renewals/Adoption AI) and Ullie Versavel (Support guidance AI). Reports to: Bhaskar Jayakrishnan (SVP CX Engineering). [See cx-engineering.md -> Shubha Pant section; cx-org-structure.md -> Lavanya Gopalakrishnan and Emma Carpenter sections]

Richard Froom -- Cross-domain connections: Connects to: AVF/CXTM (T&V tooling) + CAF/NaC API/SaC AI Assistant (SaC tooling) -> SVS (PS Transactional), CAIT (PS Subscription), SaC (PS Subscription) -> theater PS teams and CX Centers. CXPM counterpart: Greg Leider (SaC lead; T&V owned by Patrick Pless, peer to Greg, both under Milton Hilliard). On-prem lead for Cisco IQ (CAF OVA deployment, SaC AI Assistant). Reports to: Bhaskar Jayakrishnan. [See cx-engineering.md -> Richard Froom section; service-portfolio.md -> SVS, CAIT, SaC offer sections]

AVF (Automated Validation Framework) -- Cross-domain connections: Built by: Rosilina Varughese under Richard Froom (CX Engineering). Product direction owned by: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. Enables: SVS and CAIT (and C&R). Transacted via: Cisco PS Transactional (SVS) and Cisco PS Subscription (CAIT). Delivered by: Wes Moss org (CX Centers / Americas). Runs on: Cisco IQ (Data Fabric integration, Polarity UI target; GA Q4 FY26). Predecessor: CXTM (transitioning to AVF). [See cx-engineering.md -> AVF/CXTM section; service-portfolio.md -> SVS and CAIT sections; cx-pm-and-product-strategy.md -> T&V PM team]

Cisco Professional Services Subscription (formerly Lifecycle Services / LCS) -- Cross-domain connections: Current name: Cisco Professional Services Subscription (formerly Lifecycle Services / LCS; formerly Business Critical Services / BCS). Renamed: Dec 14 2025. Offers transacted: SaC, CAIT, AFM, Outcome Services, Expert-as-a-Service, Attached Services. CXPM owner: Surbhi Kaul (VP Offer and Services PM) -> Greg Leider (SaC lead) and Patrick Pless (T&V lead), both under Milton Hilliard. [See service-portfolio.md -> PS Subscription vehicle section; cx-pm-and-product-strategy.md -> Surbhi Kaul section]

Cisco Professional Services Transactional (formerly AS-T/PS-T) -- Cross-domain connections: Current name: Cisco Professional Services Transactional (formerly Advanced Services Transactional / AS-T; also PS-T). Renamed: Dec 14 2025. Offers transacted: SVS, PDI. CXPM owner: Surbhi Kaul (VP Offer and Services PM) -> Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. [See service-portfolio.md -> PS Transactional vehicle section; cx-pm-and-product-strategy.md -> T&V PM team]

Executive interpretation
For a senior leader, Cisco IQ should be understood as the shared digital execution substrate for CX applications.
For an engineer, Cisco IQ should be understood as an opinionated internal platform with a reusable control plane, data plane, and developer workflow.
For CX offer teams, Cisco IQ should be understood as one of the main ways Cisco turns support and lifecycle strategy into software-enabled customer experience.