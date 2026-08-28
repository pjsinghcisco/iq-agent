Ownership and SRE Operating Model

Cisco IQ is owned and operated through a layered model inside CX Engineering rather than by a single monolithic application team. Platform-building responsibility is split across engineering sub-teams, while Site Reliability Engineering (SRE) provides the deployment, infrastructure, observability, and release discipline that keeps the platform operable at scale. Ownership is distributed across applications, foundation services, connector and runtime services, AI capabilities, reliability engineering, and engineering operations.

Why ownership mapping matters

Cisco IQ spans many shared services and runtime layers. Clear ownership is required for product decisions, incident response, roadmap coordination, and cross-team execution. The ownership shape matches the platform itself: Cisco IQ is not just front-end code, so ownership is correspondingly distributed across infrastructure, application engineering, data foundation, AI, governance, and architecture.

Core ownership map
Group or team	Primary ownership area	Confidence
CX Platform Core	Core platform services such as Identity and Access Management (IAM), Business Agent Query Service (BAQS), Data Fabric platform evolution, common platform support	High
Site Reliability Engineering (SRE)	CI/CD, release orchestration, infrastructure, observability, performance testing, operational support	High
Common Services Group	Reusable application services such as lifecycle, knowledge store, notifications, audit, secrets, registry	High
AZ-team	IAM, authentication, API authorization, multi-tenancy, data authorization, API gateway, telemetry-related control-plane work	Medium
UI and UX	Cisco IQ UI framework, shared design system, application UI support	High
Data Fabric engineering	Data platform capabilities, searchable data store, ETL, multi-tenancy in data access, on-prem Data Fabric work	High
Leadership table

The clearest named ownership pattern from platform evidence and GA readiness sources is shown below.

Leader	Canon title	Role in Cisco IQ context
Bhaskar Jayakrishnan	SVP, CX Engineering and interim leader of CX Product Management	Executive owner of the broader engineering organization that houses Cisco IQ, and interim leader of CX Product Management
Ran Ilany	VP, Engineering	Leads Platform Infrastructure and Services; also evidenced as Platform and SRE service group leader in GA readiness material
Chris Dexter	VP, Engineering	Leads Applications and Data Foundation; GA Readiness presenter; drives asset and data foundation and internal analytics-oriented use cases
Shubha Pant	VP, Data and AI/ML	Anchors AI Engineering dimension; AI model design, evaluation frameworks, internal AI consulting, and incubation
Smita Nambiar	Director, Engineering Project and Program Management	Leads Engineering Operations; GA Readiness presenter; coordinates technical program management, documentation, and development-process governance
Richard Froom	Platform delivery leader	On-Prem Services leader in GA testing; leads SaC tooling engineering (CAF, NaC API, SaC AI Assistant) and AVF engineering stream; connector and hybrid runtime

Bhaskar Jayakrishnan -- Cross-domain connections: Connects to: all CXPM leaders (Surbhi Kaul, Vikram Rao, Evan Parthenis, Dan McQuade, Hanan Bercu, Mike Wey) and all CXE leaders (Chris Dexter, Ran Ilany, Shubha Pant, Richard Froom). Executive owner of Cisco IQ (SaaS and IQ Link GA beginning of Q4 FY26; IQ Virtual Appliance (air-gapped) GA Q1 FY27; IQ Virtual Appliance (tethered) GA Q2 FY27; ~42% FY26 CXE resourcing). Delivery counterparts: Buffy Ransom (CX Centers), Eric Knipp (Americas), Adele Trombetta (EMEA), Jacqueline Guichelaar (APJC). Dual role: SVP CX Engineering + interim CXPM leader. Reports to: Liz Centoni (EVP/CCXO). [See cx-engineering -> CXE leadership | cx-pm-and-product-strategy -> CXPM leadership | cx-org-structure -> CX exec | key-people-directory -> Bhaskar Jayakrishnan]

Ran Ilany -- Cross-domain connections: Connects to: Cisco IQ platform foundation, Data Fabric, IAM/RBAC, AI Framework, SRE → Cisco Support tiers (Basic/Standard/Signature post Apr 27 2026). Product counterpart: Hanan Bercu (Director PM, Cisco IQ Platform and Outshift/Lightspin under Bhaskar Jayakrishnan). Delivery counterpart: Buffy Ransom (CX Centers). Reports to: Bhaskar Jayakrishnan (SVP CX Engineering). [See cx-engineering -> Platform Infrastructure | cisco-iq-platform -> SRE | cx-pm-and-product-strategy -> Hanan Bercu | key-people-directory -> Ran Ilany]

Chris Dexter -- Cross-domain connections: Connects to: TAC AI Assistant, Quicker/TAC Manager Hub, TDI, Automation Finder (support tooling) → Cisco IQ (application runtime) → CX Centers / TAC (Buffy Ransom). Product counterpart: Vikram Rao (VP CXPM Platform and Tools). Direct report leading TAC AI workflow: Koree Mires. Reports to: Bhaskar Jayakrishnan (SVP CX Engineering). [See cx-engineering -> Applications and Data Foundation | service-portfolio -> TAC tooling | cx-org-structure -> CX Centers | key-people-directory -> Chris Dexter]

Shubha Pant -- Cross-domain connections: Connects to: AI model/agent frameworks, A2A, MCP (AI incubation) → Cisco IQ AI Framework → CX Assistant for Renewals and Adoption (Lavanya Gopalakrishnan / CS) + RRA AI tools (Emma Carpenter). Product counterpart: Vikram Rao (VP CXPM Platform and Tools). Reports to: Bhaskar Jayakrishnan (SVP CX Engineering). [See cx-engineering -> AI Framework | iq-ai-framework.md -> AI Framework section | cx-pm-and-product-strategy -> Vikram Rao | key-people-directory -> Shubha Pant]

Smita Nambiar -- Cross-domain connections: Connects to: Cisco IQ GA Readiness (Q4 FY26 presenter) → all CXE sub-team delivery coordination. Product delivery PMO anchor. Reports to: Bhaskar Jayakrishnan. [See cx-engineering -> Engineering Operations | iq-platform-foundation.md -> GA milestones | key-people-directory -> Smita Nambiar]

Common Services Group subteam ownership
Subteam	Owned areas
Cortex team	Lifecycle, Knowledge Store, Email Notification Service, Webex integration
Joli team	AI Orchestration Agent, in-app notifications, audit log
Sonic team	API Registry, Secret Manager Service, Artifact Store
AZ-team ownership signals
Area	Evidence-derived ownership interpretation
IAM and authentication	Strongly associated
API authorization	Strongly associated
Multi-tenancy	Strongly associated
API Gateway	Strongly associated
Data authorization	Strongly associated
Asset-level entitlements	Strongly associated
Telemetry ingestion	Related; exact operating ownership depth is not fully documented in reviewed corpus
Platform Core accomplishment-based ownership examples
Capability	Ownership signal
IAM multi-region support and Cisco IQ domain integration	Platform Core
IAM AI agents authorization model	Platform Core
IAM and BAQS on-prem support	Platform Core
Unified E2E testing framework for platform backend components	Platform Core with SRE partnership
Observability across gateway to BAQS	Platform Core with SRE partnership
Searchable data store and multi-tenancy for Data Fabric	Platform Core / Data Fabric engineering
AI Framework marketplace and hosting	Platform Core
SRE ownership map
SRE domain	Responsibility
CI/CD	GitHub Actions, workflow patterns, enablement
Release orchestration	CDRO, approvals, promotion flow
Infrastructure	AWS, EKS, ECR, networking, shared services
Observability	Splunk metrics, logs, traces, alerts
Performance	E2E performance testing and reporting
NOC and operations	Incident management, outage response, availability reporting
UI and UX ownership map
UI and UX area	Description
Polarity UI Framework	Shared design system and component library
Cisco IQ UI	Shared user experience across SaaS and on-prem app experiences
Application support	Assets app, AI Assistant UI, platform UI support
Shared developer tooling	Monorepo, Angular-first micro-frontend enablement
Data Fabric ownership map
Capability area	Ownership reading
Searchable data store	Data Fabric engineering and Platform Core
Multi-tenancy in data access	Data Fabric engineering and Platform Core
Event-based triggers	Data Fabric engineering
On-prem Data Fabric collaboration	Data Fabric engineering with Thomas Dominic's team (CX Engineering leader context)
ETL load testing	Data Fabric engineering with SRE support
AI Framework ownership signals
Capability	Ownership reading
AI Framework platform capability	Platform Core
Marketplace evolution	Platform Core
UI workspace	Platform Core with UI and UX support
Performance and runtime support	SRE partnership
Additional accountable partners around the platform
Partner function	Role in operating model
CX Product Management (CXPM)	Defines offer and capability requirements
CX Centers	Delivery and support execution partner, especially for support workflows
Cisco IT and CETO	External dependency partner for some case and workflow systems
STO and InfoSec	Security and compliance dependencies
Carlos Pereira, Cisco Fellow and Chief Architect	Platform Architecture Committee (PAC) approver for platform concept commits; provides architectural oversight

Carlos Pereira -- Cross-domain connections: Cisco Fellow and Chief Architect in Liz Centoni direct staff. PAC approver for Cisco IQ platform concept commits. Cross-portfolio architecture authority adjacent to CX Engineering. Reports to: Liz Centoni. [See cx-org-structure -> Liz Centoni direct staff | cx-engineering -> PAC | key-people-directory -> Carlos Pereira]

Milton Hilliard -- Cross-domain connections: Connects to: SaC offer (via Greg Leider) → CAF/NaC API/SaC AI Assistant → Cisco PS Subscription. Also anchors T&V thread (via Patrick Pless → Mac Carr, Radha Shastri) → SVS (PS Transactional) + CAIT (PS Subscription). Q4 FY26 post-GA narrative lead for Cisco IQ. Reports to: Surbhi Kaul (VP CXPM Offer and Services PM). [See cx-pm-and-product-strategy -> CXPM leadership | service-portfolio -> SaC, SVS, CAIT | key-people-directory -> Milton Hilliard]

Key named individuals in platform delivery (Q3/Q4 FY26)
Individual	Role in platform context
Bhaskar Jayakrishnan	SVP, CX Engineering and interim CX Product Management; platform executive sponsor
Milton Hilliard	Q4 FY26 narrative lead for Cisco IQ post-GA release strategy
Smita Nambiar	GA Readiness presenter (Q3 FY26); platform delivery leadership; Engineering Operations
Chris Dexter	GA Readiness presenter; Assets service group leader; Applications and Data Foundation
Ran Ilany	GA Readiness presenter; Platform and SRE service group leader
Richard Froom	On-Prem Services leader in GA testing; leads SaC tooling engineering (CAF, NaC API, SaC AI Assistant) and AVF engineering stream
Thomas Dominic	CX Engineering leader; SaC tooling contributor (CAF, NaC API, SaC AI Assistant)
Chandini Goli	SaC tooling contributor (explicitly identified in user-verified sources)
Greg Leider	CXPM product management lead for Services as Code
Radha Shastri	CXPM product manager for Test and Validation
Patrick Pless	CXPM product manager for Test and Validation
Mac Carr	CXPM product manager for Test and Validation
Wes Moss	US delivery leadership for SVS and CAIT delivery (CX Centers/CX Delivery)
Rosilina Varughese	CX Engineering contributor in CXTM to AVF stream under Richard Froom
Ownership caveats

Not every team boundary is formally documented in one place. Some ownership is inferred from accomplishment lists and Confluence page trees. Where the available corpus is not explicit, gaps are marked rather than resolved with unverified assumptions. Application teams build on top of the federated ownership model, and roadmap-specific contacts attach to particular applications or workstreams such as IQ SaaS, IQ OnPrem, Data Fabric, AI Framework, AVF, and notifications.

Platform Core, SRE, Common Services, AZ-team, Data Fabric, and UI/UX form the main shared-platform spine. CXPM and delivery organizations then consume and shape this spine for offer execution.

SRE role and objectives

SRE owns the operating model that turns Cisco IQ from design into dependable runtime behavior. The SRE corpus spans CI/CD, release orchestration, infrastructure, observability, performance testing, and support processes. This is not incidental support: it is a core operating layer for the platform. Without SRE, Cisco IQ would not be able to support multi-region runtime, coordinated releases, on-prem variants, or the controlled rollout model needed for enterprise CX applications.

SRE objective	Description
Safe automation	Standardized builds, scans, and releases
Runtime reliability	Health checks, verification, incident response
Scalable operations	Shared processes across environments and apps
Developer enablement	Self-service where safe, support paths where needed
Release governance	Progressive promotion with approval controls

What SRE owns in practice:

Continuous Integration and Continuous Deployment (CI/CD)
deployment and release orchestration
infrastructure access and platform environment management
observability, logging, dashboards, and alerting
performance testing
24x7 Network Operations Center (NOC) operationalization
support intake for infrastructure, CI/CD, and deployment requests

Ran Ilany -- Cross-domain connections: Connects to: Cisco IQ platform foundation, Data Fabric, IAM/RBAC, AI Framework, SRE → Cisco Support tiers (Basic/Standard/Signature post Apr 27 2026). Product counterpart: Hanan Bercu (Director PM, Cisco IQ Platform and Outshift/Lightspin under Bhaskar Jayakrishnan). Delivery counterpart: Buffy Ransom (CX Centers). Reports to: Bhaskar Jayakrishnan (SVP CX Engineering). [See cx-engineering -> Platform Infrastructure and Services | iq-ownership-sre.md -> SRE operating model | key-people-directory -> Ran Ilany]

CI/CD pipeline

Cisco IQ uses GitHub Actions as the main build and CI/CD entry point. Actions are disabled by default in the CXEPI org and must be explicitly enabled. Pipelines call centrally maintained reusable workflows.

Primary workflows
Workflow	Main use case
cxp-sbx-eks-fast-track-deploy.yml	Sandbox-oriented fast iteration
cxp-eks-service-deploy.yml	Standard service deployment across environments with CDRO
Standard pipeline stages
Stage	What happens
Validations	YAML and config validation
Build and test	Dependency install, compile, unit and integration tests
Security scans	Wiz, Trufflehog, SonarQube, SBOM generation
Platform config deploy	Lifecycle-driven deployment where applicable
Build Docker image	Container packaging
Push to ECR	Artifact publish
Deploy to EKS	Runtime rollout
Verify deployment	Health and smoke checks

Most standard pipelines are documented at roughly 10 to 20 minutes. Fast-track sandbox flows are shorter.

Pipeline control inputs
.github/workflows/ci.yml
.github/params.yml
environment-specific approval groups for nprd and prod
artifact registry settings
deployment target selection
Security in CI/CD

GitHub Actions enablement is controlled centrally. Security scanning is built into the standard path. Registry access and runtime artifact publication are standardized. Best-practice guidance explicitly states: never commit secrets.

Deployment

The documented release model has two distinct operating paths:

Path	Environments	Operating pattern
Developer deployments	sandbox, dev	Application developers push code, GitHub Actions deploy automatically, and CloudBees CD/RO (CDRO) orchestrates without approval gates. Designed for rapid iteration.
Platform release	nprd, prod	Platform team coordinates multi-service releases using cx-platform-release. CDRO approval gates apply and rollout proceeds region by region using coherent service sets and version tags.

This split explains how Cisco IQ balances speed and control: developers can iterate quickly in lower environments, but shared platform releases in staging and production use formal orchestration and approval workflows.

CDRO role

CloudBees CD/RO (CDRO) orchestrates deployments and approvals. It creates audit trails, coordinates Terragrunt plan and apply flows, and manages release-note generation and staged promotion.

ArgoCD architecture and five-tier hierarchy

The deployment architecture is GitOps-based and hierarchical. Cisco IQ uses a five-tier ArgoCD ApplicationSet pattern. Tiers 1 through 4 auto-cascade after the initial trigger. Tier 5 subservice applications require controlled manual sync. That design supports service discovery, scale, and environment isolation while preserving production control.

Deployment rollout model
Model	Documented status
Progressive regional rollout	Explicitly documented and standard
Manual approval gates for nprd and prod	Explicitly documented and standard
Canary deployment	Not confirmed as an explicit standard in available corpus
Blue-green deployment	Not confirmed as an explicit standard in available corpus

Teams should not assume canary or blue-green are absent, only that they are not documented in the current reviewed material. Cisco IQ clearly supports controlled progressive rollout and staged approvals as the confirmed standard.

Kubernetes deployment requirements

All application deployments must include:

nodeSelector: applications: cx-platform
toleration for applications/cx-platform:NoSchedule

These requirements isolate application workloads from platform infrastructure nodes, improve predictability and cost management, and make workload placement policy explicit.

Additional Kubernetes best practices: resource requests and limits, liveness and readiness probes, pod disruption budgets, and autoscaling where applicable.

Deployment verification model
GitHub Actions logs show pipeline stage results.
CDRO shows orchestration stage progress.
kubectl can confirm pod placement, logs, and rollout state.
Health endpoints confirm application readiness.
Infrastructure operating footprint

The Cisco IQ environment and platform footprint:

dev and sandbox in us-west-2 for development and experimentation
nprd across us-west-2, eu-central-1, and ap-southeast-2 for staging and pre-production validation
prod across us-west-2, eu-central-1, and ap-southeast-2 for live operations

Major shared operating surfaces that matter to Cisco IQ teams:

CDRO for release orchestration
Artifactory and Amazon Web Services (AWS) registries for artifacts
Splunk Observability and Splunk Platform for telemetry and analysis
infrastructure-as-code repositories and architecture documentation
Observability
Observability stack summary
Signal	Platform
Metrics	Splunk Observability
Traces	Splunk Observability
Logs	Splunk Platform
Observability access model
Splunk Observability requires membership in CX-Splunk-O11Y-Users.
Splunk Platform requires SplunkCloud-CXCloud-SG1-Platform Analyst through OneAccess.
Metrics model

Teams are expected to monitor application and infrastructure metrics. Data Fabric publishes specific ETL metrics. Dashboards can include request rate, error rate, p50/p95/p99 latency, CPU, memory, business KPIs, and SLI/SLO views.

Logs model

Logs are searched through environment indexes:

cxp-cloud-sandbox
cxp-cloud-dev
cxp-cloud-nprd
cxp-cloud-prod
Tracing model

OpenTelemetry auto-instrumentation is available for Java, Node.js, Python, and Go. Teams add language-specific annotations to Helm chart pod templates.

Runtime	Annotation
Java	instrumentation.opentelemetry.io/inject-java
Node.js	instrumentation.opentelemetry.io/inject-nodejs
Python	instrumentation.opentelemetry.io/inject-python
Go	instrumentation.opentelemetry.io/inject-go
Alerting model

Splunk Observability uses detectors. Splunk Platform can use scheduled search alerts. Recommended alerts include high error rate, slow response time, service down, high memory usage, and failed deployments.

Severity	Typical expectation
Critical	Immediate response
Warning	Response within hours
Info	Awareness, not urgent action
Observability best practices

Logging: use structured JSON logs, include correlation IDs, avoid sensitive data, use clear log levels.

Metrics: instrument critical paths, track application/infrastructure/business metrics, avoid metric explosion, include environment and cluster context.

Dashboards: team-specific naming, actionable panels, no duplication, add region/environment/service context.

The observability guides also document common failure modes including missing logs, missing traces, alert misconfiguration, and access issues.

Performance testing

Cisco IQ treats performance as a release-readiness topic, not only as an operations concern. Both SaaS and on-prem are in scope for performance testing. Data Fabric, UI, platform services, AI assistants, and connector flows all appear in performance planning material. Performance data and dashboards are part of release reporting.

Performance ownership model
Team	Responsibility
CXPM	Define requirements and SLAs
SRE and Performance team	Design and execute tests, report and sign off
Development team	Fix issues and provide data updates
TPM	Ensure readiness and track issues
Test types
Test type	Purpose
Smoke	Fast basic validation
Sanity	Quick workflow performance check
Endurance	Detect saturation, leaks, and stability issues
Release test	Near-production E2E validation
SRE executive interpretation

SRE is the institutional discipline that allows Cisco IQ to function as a shared platform rather than an uncontrolled engineering estate. The platform's release quality, outage learnings, and multi-region discipline all depend heavily on SRE patterns. Cisco IQ is as much an operating discipline as it is a software platform: engineered for reuse, but operated with explicit controls for deployment, release, observability, and support.

For a new CX leader or engineer, the practical takeaway is: Cisco IQ is platform-owned, but not by one narrow platform team. Engineering ownership is federated by layer while operational ownership is standardized through SRE patterns. Application teams build on top of that model, and roadmap-specific contacts attach to particular applications or workstreams such as IQ SaaS, IQ OnPrem, Data Fabric, AI Framework, AVF, and notifications. That operating model is one reason Cisco IQ can scale across support experiences, internal CX workflows, and Professional Services tooling simultaneously.