Applications and Use Cases on Cisco IQ

Cisco IQ is not only platform plumbing. It is a runtime for real CX applications that customers, partners, support engineers, and delivery teams use. The source set shows two broad categories of use case: Support Services experiences delivered as part of the Cisco IQ support offering, and Professional Services delivery applications that use Cisco IQ as their runtime and control plane. Together these make Cisco IQ the convergence point where delivery applications, shared services, and offer-specific workflows are assembled into one operating model.

High-confidence Cisco IQ applications and experiences
App or experience	Primary purpose	Primary users	Confidence
Developer Studio	Registered application view, deployment history, current deployment status	Developers	High
Data and AI Lab	Model catalog, experiments, connectors, pipelines, AI and Data Fabric interactions	Developers, platform teams	High
Assets	Asset visibility, inventory, end-of-life, service coverage, insights	Customers, support and delivery personas	High
Ask AI	AI-assisted support and data interaction	Customers and Cisco users depending on entitlement	High
Troubleshooting	Guided and AI-assisted troubleshooting flows	Support engineers, customers, delivery personas	Medium to High
Assessments	Assessment creation, execution, and reporting across Cisco IQ	Customers, partners, delivery engineers	High
Administrative experiences	User, role, account, and resource management	Admins, platform admins	High
Support Services application set

The Q4 FY26 GA readiness deck provides the clearest current snapshot of the support-oriented application surface. At GA scope, Cisco IQ includes capabilities across these domains:

Domain	Source-backed examples
Assets	Asset inventory, end-of-life reporting, service coverage, LDOS dashboards, asset criticality insights, asset tagging, asset grouping
Security and field notices	Security advisories, field notices, hardening insights, hardening recommendations, configuration best practice insights, health risk insights
Case workflows	Case management, case insights, self-serve troubleshooting, support case metrics
AI-assisted experiences	Ask AI, AI-powered support, AI-powered insights across multiple feature areas
Assessments	Adaptive infrastructure assessments and related guided evaluation capabilities
Platform administration and telemetry	Administration, contracts, telemetry through Cisco Smart PHY Controller (CSPC), CX Agent, and CX Connector

This is enough to show that Cisco IQ is the main digital surface for Support Services modernization. It combines installed base, lifecycle, security, case, and AI workflows in one platform instead of treating them as separate systems.

GA Tier Capability Detail (Q4 FY26 GA, April 24 2026)

The Q4 FY26 GA launch was presented by Smita Nambiar, Chris Dexter, and Ran Ilany on March 20, 2026. Milton Hilliard provided the Q4 FY26 strategic narrative for the post-GA release phase. The following table reflects the committed GA capabilities by tier at launch:

Feature Area	Basic	Standard	Signature
Assets	Asset inventory, End of Life report, Service coverage report, LDOS Dashboard	End of Life Insights, Service coverage Insights, LDOS Insights, Asset Criticality Insights, Asset tagging	
Security and Field Notices	Security Advisories, Field Notices	Security Advisory Insights, Security Hardening Insights, Security Hardening Recommendations, Field Notices Insights, Configuration Best Practice Insights, Health Risk Insights	Configuration Best Practice Recommendations
Case Management	Case Management	Case Insights, Self-serve Troubleshooting	
AI	LDOS planning, Case management, Free-form text, Fast-track case resolution, Security advisories, Security hardening	Configuration assessments, AI Assistant support for Health Risk Insights, Device-level error and alert troubleshooting	
Assessments	Adaptive Infrastructure Assessments	Configuration assessments	

Q4 FY26 assessment planning also introduced a ranked ownership model for the next wave of Cisco IQ assessment capabilities:

Priority	Category	Capability	PM Owner	Engineering Owner
1	Asset and Lifecycle Management	Asset Inventory	Casey Holdway / Kirtee Yadav	Kara Adams Owen
2	Asset and Lifecycle Management	Asset and License Utilization (LDOS, hardware, software, license)	Casey Holdway / Kirtee Yadav	Kara Adams Owen
3	Asset and Lifecycle Management	Certificate Lifecycle	Steve Holl / Shaurya Gupta	Ullie Versavel
4	Software and Configuration Posture	Software Conformance and Recommendations	Steve Holl / Shaurya Gupta	Ullie Versavel
5	System Availability and Health	Priority Bug Exposure	Steve Holl / Shaurya Gupta	Ullie Versavel
6	System Availability and Health	Field Notice Exposure	Srinivas Gudipati / Jinkle Jose	Ullie Versavel
7	Software and Configuration Posture	Configuration Posture	Anu Singh	Ullie Versavel
8	Security and Compliance	Security Posture (advisories, hardening, threat)	Srinivas Gudipati / Jinkle Jose	Ullie Versavel
9	Security and Compliance	Post-Quantum Cryptography (PQC) Readiness	Tim Rowley	Manish Jain / Ullie Versavel
10	Benchmarking	Peer Benchmarking	Roland Chong / Gary Davis	Kara Adams Owen
11	Troubleshooting and Support	Troubleshooting	Elham Nosrati	Koree Mires
12	Troubleshooting and Support	Support Cases	Elham Nosrati	Koree Mires
13	Troubleshooting and Support	Show Tech Collection for Cases	Elham Nosrati	Koree Mires

The same plan clarifies CX Product Management (CXPM) category ownership and Senior Technical Team (STT) alignment:

Assessment category	CXPM ownership
Asset and Lifecycle Management	Casey Holdway / Kirtee Yadav
Software and Configuration, plus Performance and Capacity	Shaurya Gupta (STT counterpart: Steve Holl)
Security and Compliance	Srinivas Gudipati (STT counterpart: Tim Rowley)
Peer Benchmarking	Roland Chong / Gary Davis
Troubleshooting and Support	Elham Nosrati

Assessment coverage metrics explain why Q4 FY26 focused on maturing core capabilities before pushing broader expansion:

Coverage metric	Q4 FY26 position
FY26 product revenue relevance baseline	$41.4B
Cisco Support Basic product coverage	Troubleshooting 98%, Connected Assets 74%, Assessments 74%
Cisco Support Standard premium assessment motion coverage	Troubleshooting 98%, Connected Assets 74%, Assessments 43%
Strategic goal	Expand assessment coverage from 43% to 80%, unlocking about $15B per year in additional product revenue relevance
Portfolio constraint	Architecture expansion beyond core priorities was deferred out of Q4 FY26 to mature core Cisco IQ capabilities

Within the Security and Compliance roadmap, Post-Quantum Cryptography (PQC) Readiness is new in Q4 FY26. It is ranked priority 9, owned by Tim Rowley on the PM side and Manish Jain plus Ullie Versavel on the engineering side.

The roadmap also tracks parity against high-volume Professional Services (PS) assessment reports delivered by Customer Experience Centers (CXC):

PS assessment report	Annual volume	IQ parity at GA	IQ parity by end of Q4 FY26
Hardware Lifecycle Milestone Checks	4,000	Yes	Yes
Security Advisory Customer Impact Assessment	4,000	Yes	Yes
Software Analysis and Release Standards	8,000	Partial	Partial, software recommendations still needed in Q1 FY27
Syslog Analysis	2,400	No	Yes
Total PS assessment reports delivered	27,700	14,700 parity	17,700 parity

Additional capabilities across all tiers: Predictive Asset Insights, AI-Powered Support (Ask AI), Administration, Contracts and telemetry via CSPC, CX Agent, and CX Connector, Asset Grouping.

Note: Items described as AI-powered are noted in source as AI-assisted features. CSPC is a legacy collector being replaced by Cisco IQ Connector in new deployments. GA regression testing target was 95% pass rate; overall readiness was measured and tracked through FCSRR criteria including test coverage, open defects, API automation, and documentation readiness.

Cisco AI Assistant for Support -- Cross-domain connections: Built by: Chris Dexter / Koree Mires org (CX Engineering). Product direction owned by: Vikram Rao (CXPM Platform and Tools). Enables: TAC support workflows and case resolution. Delivered by: CX Centers / TAC (Buffy Ransom). Runs on: Cisco IQ (Cisco Support Standard and Signature tiers). [See cx-engineering.md -> TAC AI section; cx-pm-and-product-strategy.md -> Vikram Rao section]

TDI (TAC Data Insights) -- Cross-domain connections: Built by: Chris Dexter org (CX Engineering). Product direction owned by: Vikram Rao (CXPM Platform and Tools). Contains: Automation Finder (30% case automation target FY26) and AEM (Q4 FY26 event-driven fault resolution MVP). Delivered by: CX Centers / TAC (Buffy Ransom). Runs on: Cisco IQ. [See cx-engineering.md -> TDI section; service-portfolio.md -> support services section]

AEM (Adaptive Event Management) -- Cross-domain connections: Commercial vehicle: Cisco Support Signature (Q4 FY26 MVP). CXPM owner: Vikram Rao (Platform and Tools). CXE tool: part of TDI (TAC Data Insights; Chris Dexter org). Delivery org: CX Centers / TAC (Buffy Ransom). Cisco IQ surface: event-driven fault resolution capability within Signature tier. [See service-portfolio.md -> Cisco Support Signature section; cx-pm-and-product-strategy.md -> Vikram Rao section]

Q4 FY26 Roadmap Commitments

Q4 FY26 follows the first post-GA release cycle. Strategic priorities per Milton Hilliard's Q4 narrative are:

Increase capabilities at the Signature level to support premium services upsell motion.
On-Prem Air-Gapped GA delivering SaaS equivalency for Basic and Standard tiers.
Partner EFT to energize partners into driving customer adoption (30 partners globally across two personas).
Deepen value of Q3 GA capabilities already in customers' hands.
Capability	Tier	Description
Asset Integrity and Reconciliation	Basic	Bi-directional reconciliation between installed base and customer Configuration Management Database (CMDB)
Partner SaaS EFT	Basic	Partner onboarding, consent, data masking, and partner access to Cisco IQ applications
Asset Context and Lifecycle	Standard	Asset tag management and self-service decommissioning workflows
Asset Trends and Coverage Accuracy	Standard	Refines asset coverage accuracy and asset trend accuracy
API External Service	Standard	External APIs deliver feature and data parity across Home, Assets, and Assessments
Assessment Configuration and Scheduling	Standard	Run Now execution and custom schedules for collections and assessments
AEM Core Logic and UI	Standard	Automated Event Management (AEM) for fault resolution with actionable insights
Case Workflow Automation	Standard	Contextual case opening, remote TAC access, draft cases, and automated telemetry and log attachment
Conversational Intelligence	Standard	Multi-modal support, structured troubleshooting guidance, clarifying questions, file upload, and live data integration
Quantum Insights	Standard	Identifies critical devices that are not yet quantum-ready
Partner API EFT	Standard	API key management, endpoints, monitoring, sandbox access, and developer resources
Asset Management Digitization	Signature	Digitizes manual delivery effort so Signature operations can scale
Config Compliance and Guidance	Signature	Network-wide expert insights and command-line interface level remedial guidance
AI-Driven Security Posture	Signature	Automated hardening checks and device remediation code
Performance and Capacity with Graph	Signature	Predictive performance and capacity insights using graph and topology data
AEM Signature MVP	Signature	Automated device checks plus telemetry and data ingestion for event-driven fault resolution
Advanced Case Insights (MSR)	Signature	Automated Monthly Status Report (MSR) reporting plus Service-Level Agreement (SLA) and Service-Level Objective (SLO) performance tracking
Health Updates	Signature	Performance metrics and improved remedial guidance

Separate Q4 FY26 platform commitments include Cisco IQ Virtual Appliance air-gapped GA preparation, Partner EFT onboarding, and AVF platform work tracked outside the support-tier capability mapping.

Q4 FY26 assessment architecture expansion targets
Capability	Q4 FY26 architecture expansion	Forward target
Software Conformance and Recommendations	Adds Enterprise Networking, with source citing 45% to 65% "SLAM" coverage metric [TBD expansion]	85% FY27 coverage target by adding Data Center UCS, ACI, Meraki, Firewall, ISE, SD-WAN, NDFC, Collaboration, and other Security architectures
Configuration	Adds Data Center UCS and ACI	GA baseline was Enterprise Networking
Security Hardening	Adds Data Center UCS and ACI	GA baseline was Enterprise Networking
Performance and Capacity	Adds Enterprise Networking as a new capability	Further architecture scaling [TBD]
Automated Event Management	Adds Enterprise Networking as a new capability	Further architecture scaling [TBD]

These targets reinforce the Q4 FY26 decision to deepen a smaller set of assessment capabilities first, then broaden architecture coverage after the core IQ assessment path matures.

Cisco Support Signature -- Cross-domain connections: Current name: Cisco Support Signature (unchanged through both rename waves). Premium support tier; AEM MVP (Q4 FY26), HTOM delivery construct, AVF upsell driver, PS pull-through. CXPM owner: Vikram Rao. Delivery org: CX Centers (Buffy Ransom). Cisco IQ surface: entitlement, AEM, AI assistant full feature set. [See service-portfolio.md -> Cisco Support Signature section; cx-pm-and-product-strategy.md -> Vikram Rao section]

Cisco Support Standard -- Cross-domain connections: Current name: Cisco Support Standard (formerly Cisco Support Enhanced; renamed Apr 27 2026). Mid-tier support; includes Conversational Intelligence and AI assistant features on Cisco IQ. CXPM owner: Vikram Rao. Delivery org: CX Centers / TAC (Buffy Ransom). [See service-portfolio.md -> Cisco Support Standard section]

Cisco Support Basic -- Cross-domain connections: Current name: Cisco Support Basic (formerly Cisco Support Standard; renamed Apr 27 2026). Entry support tier; TAC access, entitlement managed via Cisco IQ. CXPM owner: Vikram Rao. Delivery org: CX Centers / TAC (Buffy Ransom). [See service-portfolio.md -> Cisco Support Basic section]

AI for TAC Internal Tooling (Q4 FY26)

Cisco IQ includes an internal tooling track for TAC engineers and managers, separate from customer-facing capabilities:

AI Assistant for TAC Engineers objectives:

Add file-based troubleshooting with file upload and analysis inside assistant conversations.
Expand one-click case closure to customer-initiated closure across channels, with Key Performance Indicator (KPI) target of at least 40 percent of all case closures, up from 15 percent when the capability was internal only.
Add reusable prompt libraries with saved and shareable prompts, with a KPI target of 60 percent recommendation acceptance.
Add secure conversation sharing for handoffs and escalations.
Default Chat Assistant in Quicker to Auto mode so the right product-specific assistant is selected from case metadata.
Add AI-generated email workflows with tech-specific recommendations for TAC engineers.

AI Assistant for TAC Managers (TAC Manager Hub, also called Quicker) objectives:

Embed Manager Assistant into TAC Manager Hub for contextual Q&A, next-best actions, and AI-driven notification management.
Add Today's View to surface top priorities, at-risk cases, escalations, backlog hotspots, workload availability, and rationale with drilldowns.
Add AI-summarized notification digests for Medium and Low criticality items. High criticality bypasses the digest.
Integrate Customer Sentiment Analytics using TAC engineer sentiment plus CX AI Sentiment Agent signals at team, case, and customer levels.
KPI target: save 1 hour per TAC manager per week, about 2,000 hours per month across TAC.
Broader TDI integration, Today's View AI prioritization, and AI-summarized digest remain blocked into Q1 FY27 because of dependencies.

TAC Data Insights (TDI) is a Q4 FY26 foundational initiative establishing a unified, governed data insights capability that integrates TAC and enterprise data sources. Its architecture is explicitly agentic, with specialized AI agents for planning, data collection, analysis, customer context, and answer validation. TDI also supports Agent-to-Agent (A2A) protocol interfaces for platform machine access.

Automation Finder identifies, prioritizes, and assesses TAC case patterns suitable for full automation through Sherlock and Enola campaigns. KPI targets include a 70 percent reduction in subject matter expert (SME) hours to discover one automation pattern, analysis coverage for 100 percent of TAC cases, and growth from 9 to 12 patterns per quarter to 18 to 24 patterns per quarter.
Serviceability Gap Analysis analyzes TAC case data to find product serviceability weaknesses and automation gaps. KPI targets include a 70 percent reduction in SME hours to discover one serviceability gap, 100 percent TAC case coverage, and the first ROI impact analysis by the end of Q4 FY26.
Dataset Catalog provides governed discovery of available datasets with access-control enforcement.
Generative Visualizations auto-select the most effective chart for each requested insight.
Application tiers and commercial context
Cisco IQ support capabilities are framed across Basic, Standard, and Signature tiers.
Applications on the platform are not generic utilities. They directly package entitlement-dependent offer value.
For on-prem modality, Troubleshooting is initially excluded from the On-Prem release due to the inherent need for live, bidirectional communications with TAC. Assets, Assessments, Home, and Ask AI are the initial on-prem application scope.
Professional Services application set

Cisco IQ is also becoming the runtime for Professional Services tooling. The clearest example is Automated Validation Framework (AVF).

Professional Services roadmap material explicitly references:

AVF on Cisco IQ for Professional Services, SaaS
AVF on Cisco IQ for Professional Services, on-prem
common services and Data Fabric adoption for AVF
AVF notifications, scheduler, and user interface work
Test Execution Engine (TEE) and Large Language Model (LLM) proxy integration
feature parity work against CXTM or Test Automation Framework (TAF) legacy paths

This shows Cisco IQ is not only a support destination for customers. It is also an execution substrate for delivery applications used by Cisco teams and, where entitled, by customers themselves.

AVF (Automated Validation Framework) -- Cross-domain connections: Built by: Rosilina Varughese under Richard Froom (CX Engineering). Product direction owned by: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. Enables: SVS and CAIT (and C&R). Transacted via: Cisco PS Transactional (SVS) and Cisco PS Subscription (CAIT). Delivered by: Wes Moss org (CX Centers / Americas). Runs on: Cisco IQ (Data Fabric integration, Polarity UI target; GA Q4 FY26). Predecessor: CXTM (transitioning to AVF). [See cx-engineering.md -> AVF/CXTM section; service-portfolio.md -> SVS and CAIT sections; cx-pm-and-product-strategy.md -> T&V PM team]

CXTM (CX Test Automation Manager) -- Cross-domain connections: Built by: Rosilina Varughese under Richard Froom (CX Engineering). Product direction owned by: Patrick Pless, Radha Shastri, Mac Carr (CXPM T&V team). Enables: CAIT (Cisco PS Subscription) and SVS (Cisco PS Transactional). Transitioning to: AVF on Cisco IQ (GA Q4 FY26). Transacted via: Cisco PS Subscription (CAIT) and Cisco PS Transactional (SVS). Delivered by: Wes Moss org (CX Centers / Americas). [See cx-engineering.md -> CXTM section; service-portfolio.md -> T&V offer sections]

Canonical cross-domain use case: SVS and CAIT

The canonical Solution Validation Services (SVS) and Continuous Automation and Integration Testing (CAIT) scenario makes the platform role concrete and illustrates the full offer-to-platform chain:

Chain layer	Canonical mapping
Offer	SVS and CAIT are CX Test and Validation offers
Vehicle	CAIT maps to Cisco Professional Services Subscription (formerly Lifecycle Services / LCS); SVS maps primarily to Cisco Professional Services Transactional (formerly PS-T / AS-T)
Product management	CXPM defines the requirements and expected outcomes
Engineering tooling	CX Engineering builds the tooling path from CXTM toward AVF
Runtime	AVF runs as an application on Cisco IQ
Consumption	Used by customer and/or CX delivery engineer personas according to entitlement context

SVS (Solution Validation Services) -- Cross-domain connections: Commercial vehicle: Cisco PS Transactional (formerly AS-T / PS-T; renamed Dec 14 2025). CXPM owner: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. CXE tools: AVF (on Cisco IQ), Spirent. Delivery org: Wes Moss (CX Centers Americas) and theater PS teams (Eric Knipp). Cisco IQ surface: AVF app. [See service-portfolio.md -> SVS section; cx-pm-and-product-strategy.md -> T&V PM team; cx-engineering.md -> AVF section]

CAIT (Continuous Automation and Integration Testing) -- Cross-domain connections: Commercial vehicle: Cisco PS Subscription (formerly LCS; renamed Dec 14 2025). CXPM owner: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. CXE tools: AVF (on Cisco IQ; replacing CXTM), engineering by Rosilina Varughese under Richard Froom. Delivery org: Wes Moss (CX Centers Americas) and theater PS teams. Cisco IQ surface: AVF app. [See service-portfolio.md -> CAIT section; cx-engineering.md -> AVF/CXTM section]

This is the canonical example because it makes the full offer-to-platform chain visible, including the distinction between the customer-facing offer and the commercial vehicle used to transact it. Cisco IQ is where CXPM requirements and CX Engineering-built tooling turn into an actual consumable application experience.

CXTM to AVF transition

CXTM (CX Test Automation Manager) is the established test automation framework for CX Test and Validation delivery motions. Key characteristics include a microservices architecture, Representational State Transfer (REST) API integration, Jenkins orchestration, and low-code and pro-code enablement. The stated footprint demonstrates this is not an experimental side tool:

2,600+ active projects annually
40,000+ distinct test cases
200+ customers
700,000+ automated test runs to date
900+ curated reusable test cases spanning IOS-XR, NXOS, ACI, and SD-WAN

The strategic direction is not to abandon this capability area. It is to converge it into Cisco IQ through AVF. Q4 FY26 concept-commit material targets 75 percent feature parity and a unified user experience through Polarity UI. The transition path is phased: CXTM and TAF parity milestones feed into AVF; NCCM/CXTM migration tracks are ongoing; AVF availability on Cisco IQ follows phased parity goals. CXTM remains the current run-the-business delivery tool; AVF on Cisco IQ is the strategic convergence path.

Polarity UI -- Cross-domain connections: Shared Cisco IQ design system and component library. AVF Polarity UI target for Q4 FY26. Connects to: cx-engineering UI/UX ownership section. Owned by: CX Platform Core / UI+UX team under Ran Ilany org.

Rosilina Varughese -- Cross-domain connections: Connects to: CXTM and AVF (engineering ownership) -> SVS (Cisco PS Transactional) and CAIT (Cisco PS Subscription) -> Wes Moss (Americas delivery, CX Centers) -> Cisco IQ (AVF runtime, GA Q4 FY26). Product counterparts: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. Engineering manager: Richard Froom. [See cx-engineering.md -> Rosilina Varughese section; key-people-directory.md]

AVF significance

AVF is positioned as the next-generation validation application for Professional Services, with explicit linkage to SVS, CAIT, and Compliance and Remediation (C&R). It is intended to:

accelerate testing
expand test coverage
improve consistency and delivery quality
introduce agentic AI capabilities into validation workflows
support a long-term migration away from CXTM
eventually extend value into Cisco Support

That last point is important. It proves the platform can host not only customer self-service experiences but also CX delivery enablement applications, and that Cisco IQ applications may start in a Professional Services context but later become reusable across Support Services motions as the platform standardizes capabilities.

Additional offer-linked application patterns

AVF is the clearest example, but it is not the only one. The source set shows Cisco IQ also acting as the home or dependency layer for other delivery-linked applications and workflows:

Application or capability	Cisco IQ role
Migration App	Internal Professional Services application for migration planning and execution workflows
Assessments app	Delivers insights to identify and mitigate risks related to security, stability, capacity, compliance, and aging of network infrastructure. Correlates asset inventory with AI-driven insights to support proactive risk management. Depends on the Assets app for device inventory data.
Assets App	Foundation of Cisco IQ; centralized listing of all devices acting as single source of truth for device inventory. Other applications, including Assessments and AVF, depend on this data for health and security analysis. Enables search, filter, and custom views for lifecycle, coverage, and risk management.
Health Assessments	Offer-linked workflow surfaced through Cisco IQ engine and app stack
SaC AI Assistant	AI-assisted interaction over Service as Code (SaC) configuration and automation workflows, providing how-to Q&A, configuration analysis, syntax validation, and troubleshooting against repository-connected workflows; deployed on customer premises through Cisco IQ
Common Automation Framework (CAF)	Infrastructure as Code (IaC)-style framework for running SaC in customer environments, using a GitLab-centric CI/CD model with OneTouch and Standard deployment paths and air-gapped operation support
Network as Code (NaC) API	RESTful and GraphQL API service for programmatic access to NaC desired-state repositories, acting as a control-plane interface between automation applications and configuration data

CXPM ownership for SaC tooling is under Greg Leider; engineering is under Richard Froom with Thomas Dominic and Chandini Goli explicitly identified as contributors. Not all of these application patterns are at the same maturity stage. The important point is architectural direction: Cisco IQ is increasingly the shared runtime where multiple CX application families converge.

SaC (Service as Code) -- Cross-domain connections: Commercial vehicle: Cisco PS Subscription (formerly LCS; renamed Dec 14 2025). CXPM owner: Greg Leider (under Milton Hilliard). CXE tools: CAF, NaC API, SaC AI Assistant (built by Thomas Dominic and Chandini Goli under Richard Froom). Delivery org: theater PS teams (Eric Knipp / Adele Trombetta / Jacqueline Guichelaar). Cisco IQ surface: SaC AI Assistant on-prem deployment. [See service-portfolio.md -> SaC offer section; cx-engineering.md -> SaC toolchain section; cx-pm-and-product-strategy.md -> Greg Leider section]

CAF (Common Automation Framework) -- Cross-domain connections: Built by: Thomas Dominic and Chandini Goli under Richard Froom (CX Engineering). Product direction owned by: Greg Leider (CXPM SaC lead under Milton Hilliard). Enables: SaC offer. Transacted via: Cisco PS Subscription. Delivered by: theater PS teams (Americas/EMEA/APJC). Runs on: Cisco IQ on-prem (OVA deployment, air-gapped support). Components: GitLab Runner, OpenTofu, NaC API, OneTouch. [See cx-engineering.md -> CAF section; service-portfolio.md -> SaC offer section]

NaC API (Network as Code API) -- Cross-domain connections: Built by: Thomas Dominic and Chandini Goli under Richard Froom (CX Engineering). Product direction owned by: Greg Leider (CXPM SaC). Enables: SaC offer (RESTful/GraphQL interface to desired-state Git repos). Transacted via: Cisco PS Subscription. Delivered by: theater PS teams. Runs on: Cisco IQ on-prem path. [See cx-engineering.md -> NaC API section; service-portfolio.md -> SaC offer section]

SaC AI Assistant -- Cross-domain connections: Built by: Thomas Dominic and Chandini Goli under Richard Froom (CX Engineering). Product direction owned by: Greg Leider (CXPM SaC). Enables: SaC offer (AI-assisted interaction over SaC workflows; MCP-based; VS Code integration). Transacted via: Cisco PS Subscription. Delivered by: theater PS teams. Runs on: Cisco IQ on-prem. [See cx-engineering.md -> SaC AI Assistant section; service-portfolio.md -> SaC offer section]

Thomas Dominic -- Cross-domain connections: Connects to: CAF, NaC API, SaC AI Assistant (SaC toolchain) -> SaC offer (Cisco PS Subscription) -> theater PS teams (Eric Knipp / Adele Trombetta / Jacqueline Guichelaar) -> Cisco IQ (SaC AI Assistant on-prem deployment). Product counterpart: Greg Leider (CXPM SaC lead under Milton Hilliard). Engineering manager: Richard Froom. [See cx-engineering.md -> Thomas Dominic section; key-people-directory.md]

Chandini Goli -- Cross-domain connections: Connects to: CAF, NaC API, SaC AI Assistant (SaC toolchain) -> SaC offer (Cisco PS Subscription) -> theater PS teams -> Cisco IQ (SaC AI Assistant on-prem deployment). Product counterpart: Greg Leider (CXPM SaC lead). Engineering manager: Richard Froom. [See cx-engineering.md -> Chandini Goli section; key-people-directory.md]

Greg Leider -- Cross-domain connections: Connects to: SaC offer (CAF/NaC API/SaC AI Assistant toolchain) -> Cisco PS Subscription -> theater PS teams. SaC lead (peer to Patrick Pless, T&V lead); both report to Milton Hilliard. CXE counterparts: Thomas Dominic and Chandini Goli (SaC tooling). Reports to: Milton Hilliard (CXPM). [See cx-pm-and-product-strategy.md -> Greg Leider section; key-people-directory.md]

Radha Shastri -- Cross-domain connections: Connects to: SVS and CAIT (T&V offers) -> Cisco PS Transactional / Cisco PS Subscription -> Wes Moss (Americas delivery). Engineering counterpart: Rosilina Varughese (AVF/CXTM). Reports to: Patrick Pless (T&V lead) -> Milton Hilliard (CXPM). [See cx-pm-and-product-strategy.md -> T&V PM section; key-people-directory.md]

Patrick Pless -- Cross-domain connections: Connects to: SVS, CAIT, and C&R (T&V offers) -> Cisco PS Transactional and Cisco PS Subscription -> Wes Moss (Americas delivery). Engineering counterpart: Rosilina Varughese (AVF/CXTM under Richard Froom). T&V lead; reports to: Milton Hilliard (CXPM). Mac Carr and Radha Shastri report to Patrick. [See cx-pm-and-product-strategy.md -> T&V PM section; key-people-directory.md]

Mac Carr -- Cross-domain connections: Connects to: SVS and CAIT (T&V offers) -> Cisco PS Transactional / Cisco PS Subscription -> Wes Moss (Americas delivery). Engineering counterpart: Rosilina Varughese (AVF/CXTM). Reports to: Patrick Pless (T&V lead) -> Milton Hilliard (CXPM). [See cx-pm-and-product-strategy.md -> T&V PM section; key-people-directory.md]

Wes Moss -- Cross-domain connections: Connects to: SVS (Cisco PS Transactional) and CAIT (Cisco PS Subscription) -> Cisco IQ (AVF runtime). CXPM counterparts: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. Delivery counterpart: Eric McDonald (Sr Director CXC Americas PS Delivery). Reports to: Buffy Ransom (SVP CX Centers). [See cx-org-structure.md -> Wes Moss section; key-people-directory.md]

Named ownership pattern around the canonical example

The canonical Test and Validation mapping also gives a useful accountability view:

Radha Shastri, Patrick Pless, and Mac Carr are named in product-management context for Test and Validation.
Richard Froom and Rosilina Varughese are named in engineering execution context for the toolchain.
Wes Moss is the user-provided example of delivery leadership in the United States.

The accountability pattern is consistent: product defines the need, engineering builds the application path, and delivery consumes it to execute the service.

Platform and lab experiences embedded into Cisco IQ
Experience	Role in platform
Model Catalog	Browse and govern models
Workspace	Run prompt engineering and training experiments
Connectors page	Inspect and manage connectors
Pipelines page	Inspect ETL pipelines and related resources
Administration pages	Manage principals, roles, groups, and accounts
Assessment-related application path
The Cisco IQ Assessment Framework was finalized as a unifying structure for assessment producers and consumers.
It includes definitions, entities and relationships, data models, API specifications, conceptual architecture, and common dependencies.
It is intended to support an increasingly agentic assessment approach.
AI-assisted application path
Cisco IQ increasingly acts as a channel for AI assistant capabilities.
Support AI features are being extended as Model Context Protocol (MCP) tools for Cisco IQ integration.
Troubleshooting sub-agents are being created and provisioned for Cisco IQ.
AI assistants are moving toward shared AI Framework hosting.
Connector and hybrid application path
Cisco IQ Connector extends the platform into customer-controlled or on-prem collection environments.
It provides a single communication channel to Cisco IQ SaaS.
It supports telemetry collection, onboarding, and direct Data Fabric ingestion patterns.
Connector replaces legacy collectors CSPC and CX Agent in new deployments.
Q4 FY26 Connector commitments include: additional discovery sources (IP ranges and protocol discovery), enhanced source management via Managed Endpoint List, FIPS 140-3 compliance, Partner Admin registration, AI-triggered execution, real-time data processing, and data masking for Partner EFT.
Partner EFT scope
Q4 FY26 Partner Early Field Trial (EFT) onboarding begins in the last week of the quarter, with GA targeted for Q1 FY27.
The EFT targets 30 partners globally, split across two personas with 15 partners each: Cisco Partner Support and Cisco Support Resale.
BEGEO ID is the operating key for partner account creation, user registration, and customer approval flows in the partner model.
Persona	Q4 FY26 EFT scope
Cisco Partner Support	BEGEO partner account setup, ongoing sync with Partner Self Service (PSS), default app visibility, app entitlements, customer filters, Cisco IQ Link and CSPC collector support, feedback capture, and EFT usage metrics
Cisco Support Resale	Partner onboarding, default role-based access control (RBAC), consent-based customer visibility, default and full installed-base visibility, app entitlements, usage metrics, and demo environment support
Partner API EFT adds API key management, endpoints, monitoring, sandbox access, and developer resources. The preliminary strategy reuses TAC APIs until a unified API strategy lands in H1 FY27.
On-prem partner support remains P1 scope.
CMS and AEM application context
QBR material points to an architectural direction where CMS (Cisco Managed Services) capabilities are increasingly based on Cisco IQ components, indicating Cisco IQ is becoming the broader CX application runtime foundation, not only a support-portal brand.
AEM (Adaptive Event Management) is a Q4 FY26 capability for Troubleshooting that enhances fault resolution with actionable insights and automation. The Signature MVP of AEM handles real-time syslog to OpenTelemetry conversion and automated device checks. AEM represents Cisco IQ's move toward proactive, event-driven support workflows.
On-prem application path
App or capability	On-prem signal
Asset app	Explicitly targeted for on-prem release alignment; committed for air-gapped modality in Q1 FY27
Assessments app	Committed for on-prem in Q4 FY26
AI Assistant on-prem	Committed for on-prem in Q4 FY26
Cisco IQ Connector	Explicitly packaged with Cisco IQ OVA in cloud-assist modality; replaces CSPC and CX Agent
Data Fabric-backed apps	On-prem parity effort documented
IAM and BAQS support	On-prem support documented for core platform capabilities
Troubleshooting app	Excluded from initial on-prem release; requires live bidirectional TAC access
Q4 FY26 on-prem scope toward Cisco IQ Virtual Appliance GA
Cisco IQ Virtual Appliance air-gapped GA targets Q1 FY27. Tethered GA targets Q2 FY27. Cisco IQ SaaS plus Cisco IQ Link reached GA on April 24, 2026, at the start of Q4 FY26.
On-prem area	Q4 FY26 scope
SLM-based local inferencing	Two-VM architecture with a controller VM for observability and a GPU node for Small Language Model (SLM) inference without cloud connectivity
Polarity Agent	Unified insights, chart selection, chart insights, and report-feasibility prompts for Assets and Assessments on-prem
Assets AI Assistant on SLM	Preset query execution and open-ended query mapping for local assistant workflows
Inference on Edge	Stable API contract, request routing, queueing, fallback, packaging, capacity targets, and failure runbooks
Scale and platform support	Non-HA multi-node scaling for air-gapped deployments, Assist excluded in Q4; Nutanix AHV and Microsoft Entra ID support added
Security and operations	RADKit audit logging and export, Generic Vault support, and FIPS 140-3 work for Connector and RADKit
Deployment guidance	Sizing calculator and Bill of Materials (BOMs) for 10K, 20K, and 50K device footprints
Offline lifecycle	Manual offline artifact upgrades for ICs, contracts, entitlements, and dynamic packages
Data Fabric on-prem	Data Fabric services, including ETL Manager, Common Messaging Service, and Secrets Abstraction Service, deployed on the appliance with 30%+ image size reduction and SaaS parity hardening
Migration	Offline migration from CSPC and CX Agent to Cisco IQ On-Prem committed through export and import workflows
Q4 FY26 milestone dates: Execute Commit on May 8, 2026; NPRD development complete on June 26, 2026; GA on July 24, 2026.
Apps that are platform services versus apps that are user experiences
Type	Examples
Platform-facing experience	Developer Studio, Data and AI Lab, Administration
Customer or delivery-facing app	Assets, Assessments, Ask AI, Troubleshooting, AVF
Hybrid	Cisco IQ Connector registration and telemetry management flows
Application gaps and caveats
Topic	Current status
Complete canonical app catalog	Unknown in a single authoritative captured page
Exact production list of all apps on IQ	Partial and distributed across docs and QBRs
Roadmap apps versus live apps	Must be separated carefully; this file avoids stating roadmap-only items as broadly live unless clearly framed
Why the use-case spread matters

This use-case spread explains why Cisco IQ is strategically different from a narrow product portal. It is trying to unify support intelligence, asset and case workflows, AI-assisted user journeys, delivery tooling, and Professional Services applications on one governed platform. Cisco IQ is already the runtime for several distinct CX experiences. The mix of developer tools, data and AI tools, support apps, assessment apps, and delivery enablement apps shows the platform is becoming the digital operating system for multiple CX motions. That is the basis for the larger CX operating model shift from fragmented tooling toward common platform execution.

How Cisco IQ Connects CXPM, CXE, and Delivery

Cisco IQ is the operational handoff point between strategy, engineering, and execution. It is where CX Product Management (CXPM) requirements stop being portfolio intent and start becoming usable applications, data flows, and delivery workflows. That is why Cisco IQ should be read as an operating model, not just a platform.

The operating chain
Layer	Primary role	Cisco IQ connection
CXPM	Defines offers, requirements, and desired customer outcomes	Determines what digital capabilities need to exist
CX Engineering	Builds tools, apps, data services, and platform foundations	Implements those capabilities on or through Cisco IQ
CX Delivery / CX Centers	Uses the resulting applications in customer execution	Consumes Cisco IQ capabilities to deliver services
Customer / Partner	Receives the experience or outcome	Interacts directly or indirectly with Cisco IQ apps based on entitlement and service context

The canonical SVS (Solution Validation Service) and CAIT (Cisco AI Infrastructure Testing) example shows this clearly. The offers themselves are not the same thing as the transaction vehicle. SVS and CAIT are customer-facing Test and Validation offers. They are commercialized through Cisco Professional Services Transactional (formerly Professional Services Transactional / PS-T and Advanced Services Transactional / AS-T) and Cisco Professional Services Subscription (formerly Lifecycle Services / LCS) respectively. CXPM defines the requirements for those offers, CX Engineering builds the validation tooling path from CXTM (CX Test Automation Manager) to AVF (Automated Validation Framework), and Cisco IQ becomes the runtime where the resulting application is surfaced for customer and delivery use.

SVS -- Cross-domain connections: Commercial vehicle: Cisco PS Transactional (formerly PS-T / AS-T). CXPM owner: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. CXE tools: AVF (on Cisco IQ), Spirent. Delivery org: Wes Moss (CX Centers Americas) and theater PS teams. [See service-portfolio -> SVS | cx-pm-and-product-strategy -> T&V ownership | cx-org-structure -> CX Centers]

CAIT -- Cross-domain connections: Commercial vehicle: Cisco PS Subscription (formerly LCS; renamed Dec 14 2025). CXPM owner: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. CXE tools: AVF (on Cisco IQ; replacing CXTM), engineering by Rosilina Varughese under Richard Froom. Delivery org: Wes Moss (CX Centers Americas) and theater PS teams. [See service-portfolio -> CAIT | cx-engineering -> AVF/CXTM | cx-org-structure -> CX Centers]

Why Cisco IQ matters in the handoff

Without a shared platform, the handoff from CXPM to engineering to delivery would remain fragmented across bespoke tools, manual workflows, and disconnected reporting systems. Cisco IQ changes that in three ways:

It gives CXPM a viable platform target for requirements, rather than forcing every offer to create custom delivery tooling.
It gives CX Engineering a reusable substrate for identity, data, AI, connector, and application services.
It gives delivery teams a common runtime through which they can execute support and professional-services motions more consistently.
Offer families and commercial vehicles
Concept	Verified meaning
Professional Services	Plan, design, implement, optimize, operate motions
Support Services	Product and solution support, entitlements, TAC access, support motions
Cisco Professional Services Subscription (formerly LCS)	Subscription transaction vehicle for Professional Services; renamed December 14, 2025
Cisco Professional Services Transactional (formerly PS-T / AS-T)	Transactional time-bound Professional Services vehicle; renamed December 14, 2025
Cisco Professional Services Attached (formerly SAS)	Attached Professional Services vehicle; renamed December 14, 2025

The December 14, 2025 rebrand unified Professional Services under a single brand with three vehicles. SKUs, pricing, renewals, quoting, ordering, and delivery processes did not change. Always show the current brand name first with the prior name in parentheses for historical continuity.

Cisco Professional Services Subscription -- Cross-domain connections: Current name: Cisco Professional Services Subscription (formerly Lifecycle Services / LCS; formerly Business Critical Services / BCS). Renamed: Dec 14 2025. Offers transacted: SaC, CAIT, AFM, Outcome Services, Expert-as-a-Service, Attached Services. CXPM owner: Surbhi Kaul (VP Offer and Services PM) → Patrick Pless (T&V lead, under Milton Hilliard) and Greg Leider (SaC lead, under Milton Hilliard). [See service-portfolio -> vehicle lineage | glossary -> LCS, BCS | cx-pm-and-product-strategy -> Surbhi Kaul]

Cisco Professional Services Transactional -- Cross-domain connections: Current name: Cisco Professional Services Transactional (formerly Advanced Services Transactional / AS-T; also PS-T). Renamed: Dec 14 2025. Offers transacted: SVS, PDI. CXPM owner: Surbhi Kaul (VP Offer and Services PM) → Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. [See service-portfolio -> vehicle lineage | glossary -> AS-T | cx-pm-and-product-strategy -> Surbhi Kaul]

Cisco Professional Services Attached -- Cross-domain connections: Current name: Cisco Professional Services Attached (formerly Solution Attached Services / SAS). Renamed: Dec 14 2025. Offers transacted: product-linked consulting, Attached Services. CXPM owner: Surbhi Kaul (VP Offer and Services PM); specific offer detail [TBD]. [See service-portfolio -> vehicle lineage | glossary -> SAS]

Commercial and delivery implications

The platform connection is not only technical. Professional Services roadmap material explicitly ties AVF on Cisco IQ to margin improvement, delivery-capacity expansion, and upsell potential. In other words, Cisco IQ is part of how Cisco scales delivery economics.

Impact area	Evidence-backed implication
Delivery efficiency	AVF standardization reduces fragmented tooling and increases execution leverage
Margin	Labor savings from AVF are modeled to improve portfolio margin
Capacity	Part of the savings is intentionally reinvested as more delivery capacity
Pull-through	Better digital service capability helps drive Signature-tier and Professional Services pull-through
Cross-portfolio reuse	Applications can begin in Professional Services and later extend into Cisco Support

This is a key onboarding insight. Cisco IQ is not valuable only because it modernizes user experience. It is valuable because it supports the economics and scalability of CX offers.

Platform-to-offer enablement map
Platform capability	Offer or motion enabled
Data Fabric	Asset intelligence, assessment data, telemetry-backed support insights, AFM syslog ingestion paths
AI Framework	Ask AI, troubleshooting assistants, recommendation engines, support workflow acceleration, TAC engineer and manager AI tools
IAM	Entitlement-aware user access and role scoping, partner RBAC, API key management
Messaging and notifications	Event-driven workflows, ETL notices, user notifications, AEM event processing
Developer lifecycle	Faster delivery of offer-supporting applications
SLM (on-prem)	AI inferencing for on-prem Cisco IQ apps without cloud connectivity
Connector	Telemetry collection, onboarding, and partner access in on-prem and SaaS modalities
Canonical end-to-end trace

For new leaders, the most useful single trace is the following:

CXPM offer definition -> Offer transacted through vehicle -> CX Engineering builds enabling tool/app -> Cisco IQ hosts or exposes the runtime -> CX Delivery or CX Centers execute -> customer receives the service outcome

Applied to the canonical Test and Validation example:

SVS or CAIT -> Cisco Professional Services Transactional or Cisco Professional Services Subscription -> CXTM to AVF engineering path -> Cisco IQ runtime -> CX Delivery / CX Centers -> Test and Validation outcome

That same pattern is reusable for Service as Code (SaC), assessments, migration, and future offer-linked applications.

Example: Support Services capability chain
Offer: Cisco Support capabilities across Basic, Standard, and Signature tiers.
Product requirement definition: CXPM defines which asset, security, case, and AI capabilities matter by tier.
Engineering implementation: Cisco IQ apps such as Assets, Ask AI, Troubleshooting, and Assessments are built or extended.
Shared platform enablement: Data Fabric, AI Framework, IAM, messaging, and observability make the apps viable at scale.
Customer delivery: customers and Cisco support roles consume the applications according to entitlement tier.
Support tier or motion	Cisco IQ contribution
Basic support capabilities	Assets (inventory, LDOS, field notices, contracts), case management, admin capabilities, Ask AI (basic)
Standard support capabilities	Insights, AI assistance, deeper asset and security intelligence, case insights, self-serve troubleshooting
Signature support capabilities	Advanced recommendations, configuration best-practice guidance, AEM advanced capabilities, advanced case insights, high-touch value layers
Example: Assessments chain
Offer theme: assessments and health-check-like motions.
Product definition: Cisco IQ Assessment Framework unifies how assessments are built and tracked.
Engineering enablement: data models, APIs, common capabilities, AI sub-agents, and report generation patterns are implemented.
Runtime: assessment apps and data pipelines run on Cisco IQ.
Example: Test and Validation chain
Offer: SVS (Solution Validation Service) and CAIT (Cisco AI Infrastructure Testing) as Test and Validation offers.
Commercial vehicle: SVS maps primarily to Cisco Professional Services Transactional (formerly PS-T / AS-T); CAIT maps to Cisco Professional Services Subscription (formerly LCS).
Product ownership: CXPM defines requirements and outcomes. Named product managers for Test and Validation include Radha Shastri (Customer Experience Product Manager), Patrick Pless, and Mac Carr.
Delivery execution: CX Engineers delivering SVS and CAIT are distributed across CX Centers and CX Delivery (theater execution). In the US, delivery is led by Wes Moss.
Engineering tooling: CXTM handles current delivery; transitioning toward AVF (Automated Validation Framework) as the successor platform capability on Cisco IQ. Engineering development is led by Richard Froom, with Rosilina Varughese explicitly called out in that stream.
Platform runtime: AVF runs as an application on Cisco IQ.
Consumption: customer and/or CX delivery personas use the app depending on entitlement and engagement context.

Radha Shastri -- Cross-domain connections: Connects to: SVS and CAIT (T&V offers) → Cisco PS Transactional / Cisco PS Subscription → Wes Moss (Americas delivery). Engineering counterpart: Rosilina Varughese (AVF/CXTM). Reports to: Patrick Pless (T&V lead) → Milton Hilliard (CXPM). [See cx-pm-and-product-strategy -> T&V PM team | service-portfolio -> SVS/CAIT | key-people-directory -> Radha Shastri]

Patrick Pless -- Cross-domain connections: Connects to: SVS, CAIT, and C&R (T&V offers) → Cisco PS Transactional and Cisco PS Subscription → Wes Moss (Americas delivery). Engineering counterpart: Rosilina Varughese (AVF/CXTM under Richard Froom). T&V lead; reports to: Milton Hilliard (CXPM). Mac Carr and Radha Shastri report to Patrick. [See cx-pm-and-product-strategy -> T&V PM team | service-portfolio -> SVS/CAIT | key-people-directory -> Patrick Pless]

Mac Carr -- Cross-domain connections: Connects to: SVS and CAIT (T&V offers) → Cisco PS Transactional / Cisco PS Subscription → Wes Moss (Americas delivery). Engineering counterpart: Rosilina Varughese (AVF/CXTM). Reports to: Patrick Pless (T&V lead) → Milton Hilliard (CXPM). [See cx-pm-and-product-strategy -> T&V PM team | service-portfolio -> SVS/CAIT | key-people-directory -> Mac Carr]

Wes Moss -- Cross-domain connections: Connects to: SVS (Cisco PS Transactional) and CAIT (Cisco PS Subscription) → Cisco IQ (AVF runtime). CXPM counterparts: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. Delivery counterpart: Eric McDonald (Sr Director CXC Americas PS Delivery). Reports to: Buffy Ransom (SVP CX Centers). [See cx-org-structure -> CX Centers Americas | service-portfolio -> SVS/CAIT | cx-engineering -> AVF | key-people-directory -> Wes Moss]

Example: Service as Code chain
Offer: SaC (Service as Code), a Cisco CX service applying DevOps methods to network operations and delivery.
Commercial vehicle: SaC is a component of Cisco Professional Services Subscription (formerly LCS).
Product ownership: CXPM for SaC is led by Greg Leider.
Engineering tooling: three key SaC tools are built under Richard Froom leadership, with Thomas Dominic and Chandini Goli explicitly identified as contributors:
SaC AI Assistant: assists Cisco DevOps/SaC users with repository-connected workflows including how-to Q&A, configuration analysis/generation, syntax validation, and troubleshooting. Integrates with internal GitHub, GitHub Cloud, and GitLab.
CAF (Common Automation Framework): framework for running SaC in customer environments. GitLab/GitLab Runner-centric CI/CD model. Includes MinIO for runner caching, RADKit toolkit, hardened NAC image, OpenTofu integration, and Traefik for reverse-proxy. Deployment modes: OneTouch (preferred, preconfigured OVA), Standard (base VM setup), and both air-gapped and non-air-gapped operation.
NaC API (Network as Code API): RESTful and GraphQL API service for interacting with Network as Code data sources. Designed around Git-backed YAML desired-state repositories. Supports CRUD-like operations and is packaged as a container image.
Combined operating model: CAF provides execution and CI/CD scaffolding, NaC API provides a programmable interface to desired-state configuration data, and SaC AI Assistant adds an AI-assisted interaction layer over those workflows.
Technical tracks covered by SaC include: ACI as Code, NDFC as Code, Meraki as Code, Unified Branch as Code, SD-WAN as Code, ISE as Code, and Catalyst Center as Code.

SaC -- Cross-domain connections: Commercial vehicle: Cisco PS Subscription (formerly LCS; renamed Dec 14 2025). CXPM owner: Greg Leider (under Milton Hilliard). CXE tools: CAF, NaC API, SaC AI Assistant (built by Thomas Dominic and Chandini Goli under Richard Froom). Delivery org: theater PS teams (Eric Knipp / Adele Trombetta / Jacqueline Guichelaar). Cisco IQ surface: SaC AI Assistant on-prem deployment. [See service-portfolio -> SaC | cx-engineering -> SaC toolchain | cx-pm-and-product-strategy -> Greg Leider]

Greg Leider -- Cross-domain connections: Connects to: SaC offer (CAF/NaC API/SaC AI Assistant toolchain) → Cisco PS Subscription → theater PS teams. SaC lead (peer to Patrick Pless, T&V lead); both report to Milton Hilliard. CXE counterparts: Thomas Dominic and Chandini Goli (SaC tooling). Reports to: Milton Hilliard (CXPM). [See cx-pm-and-product-strategy -> Greg Leider | service-portfolio -> SaC, SVS, CAIT | key-people-directory -> Greg Leider]

Richard Froom -- Cross-domain connections: Connects to: AVF/CXTM (T&V tooling) + CAF/NaC API/SaC AI Assistant (SaC tooling) → SVS (PS Transactional), CAIT (PS Subscription), SaC (PS Subscription) → theater PS teams and CX Centers. CXPM counterpart: Greg Leider (SaC lead, under Milton Hilliard) and Patrick Pless (T&V lead, under Milton Hilliard; peer to Greg). On-prem lead for Cisco IQ (CAF OVA deployment, SaC AI Assistant). Reports to: Bhaskar Jayakrishnan. [See cx-engineering -> PS Infrastructure | service-portfolio -> SaC, SVS, CAIT | key-people-directory -> Richard Froom]

Thomas Dominic -- Cross-domain connections: Connects to: CAF, NaC API, SaC AI Assistant (SaC toolchain) → SaC offer (Cisco PS Subscription) → theater PS teams (Eric Knipp / Adele Trombetta / Jacqueline Guichelaar) → Cisco IQ (SaC AI Assistant on-prem deployment). Product counterpart: Greg Leider (CXPM SaC lead under Milton Hilliard). Engineering manager: Richard Froom. [See cx-engineering -> SaC toolchain | service-portfolio -> SaC | key-people-directory -> Thomas Dominic]

Chandini Goli -- Cross-domain connections: Connects to: CAF, NaC API, SaC AI Assistant (SaC toolchain) → SaC offer (Cisco PS Subscription) → theater PS teams → Cisco IQ (SaC AI Assistant on-prem deployment). Product counterpart: Greg Leider (CXPM SaC lead). Engineering manager: Richard Froom. [See cx-engineering -> SaC toolchain | service-portfolio -> SaC | key-people-directory -> Chandini Goli]

Example: AFM chain
Offer: AFM (Automated Fault Management), a proactive service for detection of syslog-based faults on customer network devices, with near real-time alerting and automated remediation guidance. Core behaviors include automated TAC case creation with required diagnostic data attached, and API integration into customer operations workflows.
Commercial vehicle: Cisco Professional Services Subscription (formerly LCS). Historical source materials reference BCS placement; BCS is retired and Cisco Professional Services Subscription is the current vehicle.
CXE tool: AFM app on Cisco IQ.
Current status: AFM app is in RTB (Run the Business) / sustenance mode with no net-new feature enhancements committed. Strategic forward investment is described as shifting toward CVI/AI initiatives with future capability expected to supersede AFM tooling in a later horizon (FY27 directionality). New deployments and delivery support continue.

AFM -- Cross-domain connections: Commercial vehicle: Cisco PS Subscription (formerly LCS; renamed Dec 14 2025). CXPM owner: [TBD -- limited documentation in available sources]. CXE tool: AFM (syslog-based proactive fault detection; RTB/sustenance mode). Delivery org: [TBD -- theater PS teams]. Note: AFM is in run-the-business/sustenance mode; limited new investment. [See service-portfolio -> AFM | glossary -> AFM | cx-pm-and-product-strategy -> AFM ownership TBD]

Why the per-offer chain examples are strategically important
They prove Cisco IQ is not limited to support self-service.
It can also host apps that enable delivery operations and technical service execution.
They make the CXPM-to-CXE-to-platform chain explicit: product management defines requirements, engineering builds tooling, and the platform provides the runtime.
That broadens Cisco IQ from a support portal into a CX execution platform.
Offer-to-vehicle-to-platform view
Offer example	Vehicle	Delivery or execution pattern	Cisco IQ role
Support tier capabilities	Cisco Support packaging	Customer and support interactions	Host assets, AI, cases, insights, and admin capabilities
CAIT	Cisco Professional Services Subscription (formerly LCS)	Subscription Test and Validation motion	Host AVF and shared platform capabilities for execution
SVS	Cisco Professional Services Transactional (formerly PS-T / AS-T)	Project or time-bound Test and Validation motion	Host AVF and shared platform capabilities for execution
SaC and tooling (CAF, NaC API, SaC AI Assistant)	Cisco Professional Services Subscription (formerly LCS)	Delivery and automation enablement	Platform services and AI patterns used by CX Engineering-built tools
AFM	Cisco Professional Services Subscription (formerly LCS)	Subscription-based proactive syslog fault management	Engineering tooling in RTB/sustenance mode; strategic successor capability planned for FY27
Platform connection to delivery organizations
Theaters and Centers deliver CX outcomes.
Cisco IQ provides the software layer used by those delivery motions.
This matters because new leaders often see org charts but cannot infer the application chain beneath them.
Platform connection to CX Engineering
CX Engineering owns the building of predictive and AI-driven platforms for proactive and personalized customer outcomes.
Cisco IQ is one of the clearest realizations of that mandate.
Platform connection to CX Product Management
CXPM uses Cisco IQ indirectly by defining the app and feature requirements that the platform and app teams then build.
Cisco IQ lowers the cost of turning those requirements into real, scalable application capabilities.
Platform connection to customers and partners

Cisco IQ is expected to support:

customer-facing capabilities
partner roles and partner service delivery
direct API experiences for partners
on-prem and SaaS delivery models
How leaders should read Cisco IQ in the offer stack
Question	Cisco IQ answer
What is it?	Shared CX application and service platform
Who owns it?	Primarily CX Engineering platform organizations, with SRE and shared-service partners
Who defines what it should do?	CXPM and platform leadership in partnership with application teams
Who delivers outcomes with it?	Customers, partners, support teams, CX Centers, and theater delivery organizations
What does it enable?	Support, assessments, troubleshooting, data-driven insights, AI assistance, delivery applications (AVF), and automation (SaC tooling)
Final framing

The right mental model is that CXPM decides what Cisco should offer, CX Engineering decides how the capability is built, and Cisco IQ is where that work becomes operationally consumable by delivery teams and, increasingly, by customers and partners themselves.

Cisco IQ is the technical bridge between CX offer intent and actual digital execution. Without Cisco IQ, many CX apps would still be possible, but they would be slower to build, harder to govern, and much more expensive to operate independently. With Cisco IQ, CX can reuse common data, identity, AI, operations, and release capabilities across many support and service motions.

The platform's reach spans Cisco Support tiers (Basic, Standard, Signature), Professional Services offers transacted through Cisco Professional Services Subscription (formerly LCS) and Cisco Professional Services Transactional (formerly PS-T / AS-T), and CX delivery enablement tooling such as AVF, SaC tools, and AFM. That is why the platform belongs in executive onboarding, not only in developer documentation.

CX AI Assistant Q4 FY26 Agent Scope

The CX AI Assistant is organized into three specialized agents, each with distinct Q4 FY26 committed scope. The underlying architecture uses a Platform Supervisor and Common Services layer with A2A (Agent-to-Agent) framework, Data Fabric, and RAG-as-a-Service. A domain supervisor/graph routes queries to specialized agents.

Q4 FY26 release cadence: May 29, 2026; June 30, 2026; July 31, 2026. Execute Commit approved: April 29, 2026. Concept Commit completed: March 27, 2026.

Renewals Agent

The Renewals Agent supports renewal sellers within the RRA org (Emma Carpenter). Q4 FY26 committed items:

Feedback Triage and Cookbooks: ongoing refinement of cookbooks via shortcuts and automated workflows (monthly releases)
Predictive Risk Model fine-tuning: shift from binary win/loss training to churn-based training; align risk outputs to attrition reasons for actionable insights (June 2026)
Automate Cookbooks: ability for renewal sellers to execute cookbook recipes as a single workflow (July 2026)
Deal Pulse Summary exposure to Renewals Console (June 2026)
OCC (OneCiscoCRM) integration: expose risk score at CAVID level to OCC as Renewals migrates from legacy Renewals Console under IT-led console consolidation (July 2026)
Support Long Tail DCX Motion: automated personalized renewal value propositions for SMB and Mid-Market customers, starting with Secure Firewall (July 2026)
Predictive Risk Model for Professional Services: expand risk model to cover PS renewals, built in collaboration with Sastry Kuchimanchi's team (roadmap item, not fully committed in Q4)
Meraki ATR context: $650M+ ATR in Meraki Networking (Meraki Switching, Wireless, SD-WAN); Meraki support in CX AI Assistant targets Q4/Q1 FY27

Q4 FY26 KPI targets (Renewals Agent): 1,342 users onboarded; Weekly Active Users target approximately 900+ (goal: 99% of Renewals Console WAU); Weekly Retained Users approximately 850+; productivity target 8-10% of non-selling time freed; latency target under 1 second time-to-first-token.

Adoption Agent

The Adoption Agent supports CS specialists (Lavanya Gopalakrishnan org). Q4 FY26 committed items:

Solidify Dynamic Adoption Journey Foundation: refine adoption scoring, feature weighting, and product segmentation (May and June 2026)
TAP (Technical Adoption Plan) in CS Console: expose adoption planning insights via APIs, support manual adoption progression, produce ordered intents and outcomes for Success Priorities required for the TAP Pilot (June 2026)
Intent and Outcome Capabilities: pilot in Q4 FY26 (predict outcomes from peer data using industry, geo, and size); full MVP targets Q1 FY27
Expand new product support: ISE, SD-WAN, Nexus Dashboard 4.1, XDR, Secure Endpoint, Splunk (timing TBD pending data availability)
Sentiment Agent

The Sentiment Agent integrates customer sentiment signals with AI Assistant capabilities. Q4 FY26 committed:

Sentiment skills sharing (PoC, June 2026): enable TAC Managers and TAC Executives to access and consume overall customer sentiment via the AI Assistant; requires A2A integration PoC with TAC AI team to define RBAC and technical details

Not committed in Q4 (roadmap items): Splunk data ingestion for Sentiment, Sentiment Prediction, Gong integration for Sentiment.