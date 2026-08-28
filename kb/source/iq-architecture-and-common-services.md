Platform Architecture and Common Services

The documented architecture of Cisco IQ is intentionally platform-shaped. Rather than presenting a narrow application stack, the official documentation organizes the system into reusable layers: authentication and authorization, application development, platform common services, Data Fabric, AI Framework, and Site Reliability Engineering (SRE) operations. That structure is itself an important architectural clue: it shows that Cisco IQ is meant to provide a full operating substrate for CX applications, not just a user interface.

Cisco IQ combines shared control-plane services, reusable application services, data and AI platform capabilities, and an automated release and operations model into a single platform used by multiple CX applications. The architectural value proposition is simplification. Application teams focus on business logic while the platform absorbs infrastructure management and operational complexity. The same core architecture is applied across SaaS and on-prem patterns where feasible.

Architectural principles
Reuse over reinvention.
Policy and access control at the platform layer.
Versioned configuration and deployment.
Strong separation between platform configuration deployment and application code deployment.
Multi-region support where the business requires it.
Same core architecture applied across SaaS and on-prem patterns where feasible.
Platform domains
Domain	Main capabilities
Identity and access	Single Sign-On (SSO), Role-Based Access Control (RBAC), Attribute-Based Access Control (ABAC), accounts, user groups, service accounts, token exchange
Application lifecycle	Registration, schema validation, deployment tracking, Developer Studio
Common services	Messaging, secrets, audit logs, email, in-app notifications, knowledge store, outbound integrations
Data platform	Data Fabric, Unified Data Model (UDM), connectors, Extract, Transform, Load (ETL), Iceberg, Business API Query Service (BAQS)
AI platform	Model serving, retrieval, training, experiments, registry, evaluation
Runtime infrastructure	Elastic Kubernetes Service (EKS), Simple Storage Service (S3), Aurora PostgreSQL (RDS), OpenSearch, Elastic Container Registry (ECR), APISIX, ArgoCD
Reliability	Continuous Integration and Continuous Delivery (CI/CD), CloudBees Continuous Delivery/Release Orchestration (CDRO), observability, alerts, performance testing
Logical architecture layers
Layer	Role	Representative components
Experience layer	What users and developers see	CX Platform UI, Developer Studio, Data and AI Lab, app UIs
Application layer	Business capabilities and app-specific logic	Assets, assessments, AI assistants, troubleshooting apps, APIs
Shared service layer	Reusable platform services	Identity and Access Management (IAM), Message Service, Secrets Manager, Knowledge Store, notifications
Data and AI layer	Shared intelligence and data plane	Data Fabric, BAQS, AI Framework, model registry, vector retrieval
Infrastructure and operations layer	Runtime, release, and reliability foundation	EKS, S3, RDS, APISIX, ArgoCD, CDRO, Splunk
Runtime infrastructure baseline
Component	Role in platform architecture
Amazon Web Services (AWS)	Primary cloud substrate for the SaaS deployment model
Elastic Kubernetes Service (EKS)	Primary container runtime for applications and platform services
Simple Storage Service (S3)	Object storage, lakehouse storage, artifacts, and ETL event source
Aurora PostgreSQL	Shared relational database tier, metadata storage, and operational state
Elastic Container Registry (ECR)	Docker image and Helm chart registry
APISIX	API gateway and ingress control plane
ArgoCD	GitOps deployment controller
Karpenter	Node autoscaling and provisioning
Kubernetes Event-Driven Autoscaling (KEDA)	Event-driven pod autoscaling
OpenSearch	Search and analytics engine used for selected platform needs

Cisco IQ runs three distinct EKS cluster categories: SaaS cluster for multi-tenant cloud applications, OnPrem cluster for customer-deployed on-premises services, and AirGap cluster for fully disconnected customer environments. This three-cluster segmentation is the core infrastructure model for where CX Engineering applications run.

APISIX -- Cross-domain connections: API gateway and ingress control plane for Cisco IQ. Owned and operated by: SRE / Platform Core (Ran Ilany org). Connects to: cx-engineering SRE and platform infrastructure sections. All inbound traffic to Cisco IQ services routes through APISIX.

ArgoCD -- Cross-domain connections: GitOps deployment controller; five-tier ApplicationSet pattern. Owned by: SRE (Ran Ilany org). Connects to: cx-engineering infrastructure; CloudBees CDRO (release orchestration layer above ArgoCD in the approval chain). [See cx-engineering.md -> SRE infrastructure section]

Karpenter -- Cross-domain connections: Node autoscaling on EKS. Owned by: SRE (Ran Ilany org). Connects to: cx-engineering infrastructure. On-prem Karpenter support is not currently available; on-prem uses static node pools.

KEDA (Kubernetes Event-Driven Autoscaling) -- Cross-domain connections: Event-driven pod autoscaling. Owned by: SRE (Ran Ilany org). On-prem dependency concern; KEDA compatibility with on-prem EKS variant is an active open point. Connects to: cx-engineering infrastructure, on-prem architecture section.

Application flow from source code to runtime
Stage	What happens	Primary tools
Repository creation	Team creates app repository and CI config	GitHub, GitHub CLI, GitHub Actions enablement
Platform registration	App metadata and service schemas registered	Lifecycle CLI, lifecycle folder, Knowledge Store
Build and scan	Code built, tested, scanned, and packaged	GitHub Actions, SonarQube, Wiz, Trufflehog, SBOM
Artifact publish	Images and charts published	ECR, Artifactory
Deployment orchestration	Changes promoted to environments	CDRO, ArgoCD, Terragrunt where applicable
Runtime execution	Pods or services run on target platform	EKS, APISIX, shared services
Monitoring and support	Logs, metrics, traces, alerts	Splunk Platform, Splunk Observability
Separation of platform configuration and application code

This is one of the most important design choices in the documented architecture. Platform configuration is managed through the lifecycle/ folder and the cx-cli commands. Application code is deployed continuously through GitHub Actions pipelines. The practical implications are:

IAM schemas can be updated without changing application code.
BAQS definitions can be changed independently of application containers.
Data Fabric resources can be versioned as platform configuration.
Application code changes do not require re-registration of platform schemas unless lifecycle assets changed.
Authentication and authorization

Authentication and authorization are first-class platform capabilities. Cisco IQ uses Cisco Single Sign-On (SSO) for user login and an IAM gateway that validates access requests before applications and services are reached.

The documented access model supports:

user identity management
multi-tenant account management
user groups and service accounts
RBAC for role-based permissions
ABAC through resource groups
auditability of create, update, and delete actions

Access decisions are based on three composing elements:

Element	What it represents
Principal	User, service account, or user group
Role	Collection of permissions
Resource group	Dynamic collection of resources scoped by resource attributes

This access model is important because Cisco IQ is used by multiple persona types: end customers, CX delivery teams, platform administrators, developers, and internal Cisco users. The platform must therefore separate identity, tenant, organization, and entitlement context cleanly.

AZ-team (IAM, API authorization, multi-tenancy) -- Cross-domain connections: Owns: IAM, API authorization, multi-tenancy, API gateway, data authorization, and asset entitlements for Cisco IQ. Engineering owner: Ran Ilany org (VP Platform Infrastructure). Product counterpart: Hanan Bercu (Director PM, Cisco IQ Platform under Bhaskar Jayakrishnan). IAM thread connects to all applications relying on platform entitlement, including support tier feature gating (Basic/Standard/Signature). [See cx-engineering.md -> AZ-team section; cx-org-structure.md]

Basic roles
Role type	Examples
Account basic roles	Account Administrator, Account Viewer, Account Developer
Platform basic roles	Platform Administrator, Platform Viewer
Application roles	App-specific viewer, contributor, editor, and administrator patterns
User groups

User groups let administrators assign roles to multiple users or service accounts together, optionally scoped to resource groups. The platform creates an All account users group by default.

Service accounts

Service accounts support non-human authentication for deployments and runtime service-to-service calls. They are created by administrators and their tokens are shown once at creation. They are used for Lifecycle CLI, runtime API access, and programmatic integrations with shared services.

Okta Token Exchange

One especially important integration capability is Okta Token Exchange. Cisco IQ applications use internal platform JSON Web Tokens (JWT), but many downstream Cisco services require Okta JWTs. The token exchange service allows a platform application to obtain an Okta token on behalf of an authenticated user so that the application can call downstream services such as case management, return merchandise authorization, and entitlement APIs.

Step	Description
1	User logs in and the platform stores the user's Okta token by session
2	Service receives the user's internal JWT in X-AuthZ
3	Service calls the token exchange endpoint using service credentials
4	Platform returns a valid Okta access token
5	Service calls the downstream Cisco API with the returned token

Token exchange constraints: the service account must hold the TOKEN_EXCHANGER role; the base URL is reachable only inside the cluster; and some staging limitations exist because downstream services may use different Okta instances.

Okta Token Exchange is a strong architectural indicator that Cisco IQ is designed as an orchestration layer across multiple Cisco service domains, not just a self-contained portal.

IAM executive interpretation

IAM is one of the platform's strongest architectural pillars. It is not just login. It is the tenancy, entitlement, and runtime trust model for all shared platform services. RBAC handles role-based permissions; ABAC through resource groups enables data-access scoping at a resource-attribute level.

Architecture for security and tenancy
The platform validates access through an IAM gateway.
Access is defined by principal, role, and resource group.
Resource groups allow data access scoping based on resource attributes.
Service accounts support non-human access for deployments and runtime service-to-service calls.
Auditability is part of the platform design, although some services still require explicit integration rather than fully automatic capture.
Account and tenancy model
Account type	Purpose
Enterprise account	Top-level customer hierarchy account
Standard account	Regular customer account under an enterprise hierarchy
Organization	Logical company structure container
Developer account	Internal account for application development
Cisco account	Internal account for cross-account Cisco applications
Platform Administrator account	Special account for platform account management
Globalization trend in account architecture

Recent platform work shows a clear move toward globalized developer and platform-admin account management:

Topic	New behavior
Users	Global across regions
Roles	Global, inclusive union across regions
IAM operations	Global and one-time
Service accounts	Global, with US credential preservation in same-email conflicts
Asset interaction	Still region-specific where resource footprint is regional

IAM operations such as role and schema registration are becoming one-time global operations. Asset and regional resource interactions remain region-specific where the underlying data or service footprint is region-bound.

Region-aware architecture
The platform is multi-region in nprd and prod.
Multi-region registration exists for application service accounts.
Multi-region deployment exists for platform configuration.
Regional rollout through CDRO is sequential rather than simultaneously unmanaged.
This improves control, compliance alignment, and blast-radius management.
SaaS architecture characteristics
SaaS characteristic	Observed pattern
Runtime	EKS-based, API-gateway fronted, GitOps deployed
Data plane	S3, Iceberg, Postgres, OpenSearch, GraphQL, ETL services
Auth	Cisco SSO plus platform JWTs and service account credentials
Release pattern	Dev continuous deployment, nprd and prod coordinated release
Monitoring	Splunk-based metrics, traces, and logs
On-prem architecture characteristics
On-prem characteristic	Observed pattern
Packaging	OVA and platform bundle patterns
Data plane	Kafka, MinIO, PostgreSQL plus Apache AGE, Trino, Spark, Airflow, Redis, and OpenSearch
App model	SaaS apps and components increasingly expected to have on-prem support or parity
Constraints	Air-gapped operation, single-node resource constraints in some current implementations, image preload needs
Release maturity	More selective and evolving than SaaS; some capabilities still in transition
SLM support	Small Language Model (SLM) packaging enables AI inferencing on-prem without requiring cloud connectivity; committed as a P0 item for Q4 FY26
Hypervisor support	VMware ESXi 7.0.3+ documented; Nutanix and OpenShift support committed for Q4 FY26
RADKit integration	RADKit (Remote Access and Device Kit) supports automated remote device access for on-prem use cases; FIPS 140-3 compliance work is ongoing for Connector and RADKit

The on-prem stack configuration is driven through values-on-prem.yaml, which routes platform service calls to the appropriate on-prem endpoints. Some on-prem platform work remains in transition, including release packaging gaps, autoscaling dependency concerns, and event-driven coordination clarity. These should be treated as project-state signals rather than permanent platform truths.

RADKit (Remote Access and Device Kit) -- Cross-domain connections: On-prem automated device access tool. Enables automated remote device interaction for on-prem use cases including SaC tooling delivery. FIPS 140-3 compliance work ongoing. Connects to: service-portfolio.md (SaC and on-prem PS delivery); cx-engineering.md (on-prem architecture). [See cx-engineering.md -> on-prem section; service-portfolio.md -> SaC offer section]

Cisco IQ Connector -- Cross-domain connections: On-prem telemetry collection agent. Replaces CSPC (Cisco Smart PHY Controller) and CX Agent in new deployments. FIPS 140-3 compliance work ongoing. SaaS deployments: connector is optional; not required if all data is accessible via public cloud controllers (Meraki, Intersight); required if customer uses Catalyst Center or needs device-level on-prem telemetry (a significant share of SaaS customers will still need the connector). IQ Virtual Appliance (on-prem) deployments: connector is built directly into the appliance by default. Connects to: service-portfolio.md (support tier telemetry); cx-engineering.md (on-prem connector engineering). IQ Virtual Appliance (tethered) Connector GA is Q2 FY27; IQ Virtual Appliance (air-gapped) Connector GA is Q1 FY27. [See cx-engineering.md -> Connector section; service-portfolio.md -> support services section]

Architectural benefits for CX Engineering
Benefit	Engineering outcome
Reusable services	Lower duplication across tracks and offers
Central policy layer	Easier governance and compliance
Consistent onboarding	Lower ramp time for new teams
Shared observability	Faster debugging across app and platform boundaries
Standard release machinery	More predictable promotions across environments
Architectural risks and open points
Area	Current reading
Explicit canary standard	[UNKNOWN] in available corpus
Explicit blue-green standard	[UNKNOWN] in available corpus
Full on-prem parity for every SaaS service	Still evolving; not universally proven in available material
Automatic audit logging everywhere	Not yet universal; some services still log explicitly
Team boundary clarity for every platform domain	Good in some areas, partial in others
Architecture executive interpretation

Cisco IQ architecture is mature enough to be recognized as a real internal platform, not a loose collection of services. At the same time, it is still in an active consolidation phase, especially around on-prem parity, API consistency, account globalization, and agentic AI enablement.

Common Services

Common Services provide reusable cross-application capabilities so every team does not have to build its own notifications, secrets, audit, state storage, or messaging model. This is one of the main ways Cisco IQ behaves like a real platform rather than a collection of isolated applications.

Cisco IQ is used by multiple persona types: end customers, CX delivery teams, platform administrators, developers, and internal Cisco users. Common Services are therefore designed to serve that range of consumers through consistent APIs and governance. Later roadmaps repeatedly call out Common Services and Data Fabric adoption as explicit dependencies for new applications, making this layer a prerequisite for Professional Services tooling such as the Automated Validation Framework (AVF) as well as Support Services experiences.

The core ownership of Common Services is distributed across five platform domains:

Domain	Primary coverage
Identity and Access Management (IAM)	Multi-region support, Cisco IQ domain integration, RBAC and ABAC models, on-prem support and observability integration
Data Fabric and data services	Searchable data store, multi-tenancy for data access separation, OpenSearch in the consumption plane, ETL pipeline separation from app-specific configuration
AI framework and agent infrastructure	Agent marketplace and hosting, registration of platform APIs as AI tools, prompt registry and prompt streaming, Agent-to-Agent (A2A) and Model Context Protocol (MCP) toolkits
Common services and developer lifecycle	Audit logging from the API gateway, version management and deployment orchestration, cross-package dependency reuse, messaging, secrets management, semantic routing, and agent orchestration
Reliability and scale operations	End-to-end testing, performance and availability reporting, 24x7 operations and incident management, observability for SaaS and on-prem stacks, multi-region enablement

Common Services Group (Cortex/Joli/Sonic subteams) -- Cross-domain connections: Owns lifecycle, Knowledge Store, Email Notification, Webex integration (Cortex subteam); AI Orchestration Agent, in-app notifications, audit log (Joli subteam); API Registry, Secret Manager, Artifact Store (Sonic subteam). Engineering owner: Ran Ilany org (VP Platform Infrastructure and Services). These services are downstream consumers and enablers for AVF (PS tooling), SaC AI Assistant, and all Cisco IQ applications. [See cx-engineering.md -> Common Services Group section; cx-org-structure.md -> Ran Ilany org]

Common services inventory
Service	Purpose
Authentication and Authorization	Identity, roles, access scoping, token exchange
Audit Logs	Centralized tracking of user and system actions
Email Notification Service	Template-based and bulk email delivery
In-App Notifications	Role-aware in-product messaging
Knowledge Store	Versioned schema and state object storage
Message Service	Schema-validated Kafka messaging
Secrets Manager	Secure storage and retrieval of secrets
Outbound Integrations	Shared integration catalog for external tools
Software Development Kits (SDKs)	Developer abstractions for platform services
Lifecycle Integration	Platform registration and app state management
Grants and Access Control	Application-level access grant management
Shared platform value
Value	Example
Less duplicate engineering	One secrets service used by many apps
Better security posture	Service credentials, resource-scoped access, auditability
Consistent developer ergonomics	Standard APIs and SDKs
Easier operations	Fewer unique stacks to support
Authentication and Authorization

Authentication and Authorization establishes the platform's identity and access model. It is built around secure login, user and service identity, account structure, Role-Based Access Control (RBAC), and Attribute-Based Access Control (ABAC).

IAM key benefits:

Accessibility through Cisco credentials.
Security for sensitive resources.
Flexibility for org changes.
Scalability for growing principal and resource counts.
Auditability for access changes.
Granularity for resource-level control.

Access model terms:

Term	Meaning
Principal	User, service account, or user group
Role	Collection of permissions
Resource	Entity managed by platform or app
Resource group	Dynamic collection of resources
Basic role	Platform-defined account role
Application role	App-defined role within app scope

Access control composition: who can act is represented by the principal; what they can do is represented by roles; where that role applies is represented by resource groups.

Basic roles:

Role type	Examples
Account basic roles	Account Administrator, Account Viewer, Account Developer
Platform basic roles	Platform Administrator, Platform Viewer
Application roles	App-specific viewer, contributor, editor, administrator patterns

Resource groups are dynamic collections based on resource attributes. They support ABAC-like data scoping. Multiple conditions narrow membership because they use AND semantics. This is important for multi-tenant and row- or resource-aware app access.

User groups let administrators assign roles to multiple users or service accounts together, optionally scoped to resource groups. The platform creates an All account users group by default.

Service accounts are central to automation and application deployment. They are created by administrators and their tokens are shown once at creation. They are used for Lifecycle CLI, runtime API access, and programmatic integrations with shared services.

Platform Administration is environment-specific. Platform administrators can create accounts, manage users, and view or modify account state. Deleted accounts are soft-hidden first and removed later.

Newer design material shows that developer and platform-admin operations are moving to a global model. IAM operations such as role and schema registration are becoming one-time global operations. Asset and regional resource interactions remain region-specific where the underlying data or service footprint is region-bound.

Okta Token Exchange: some downstream Cisco services need Okta JWTs instead of internal platform JWTs. Okta Token Exchange Service bridges that gap. The service account must hold the TOKEN_EXCHANGER role. The base URL is reachable only inside the cluster. Some staging limitations exist because downstream services may use different Okta instances.

Authentication and authorization executive interpretation: IAM is one of the platform's strongest architectural pillars. It is not just login. It is the tenancy, entitlement, and runtime trust model for all shared platform services.

Message Service

Message Service is the platform's schema-validated Kafka eventing service. It handles topic creation, Access Control List (ACL) enforcement, schema registration, and client SDK behavior.

Component	Responsibility
Orchestrator	Topic lifecycle, auth, and grant management
Schema Registry	Schema storage and validation
Metadata Store	Topic ownership and grant tracking
SDKs	Producer and consumer abstractions for Python, Go, and Java

Message Service benefits: automated topic management, schema validation, OAuth and JWT-based auth, dead letter queue support, and multi-language SDKs.

Topic naming conventions:

Resource	Pattern
Topic	{namespace}.{topic_name}
Dead Letter Queue (DLQ)	{namespace}.{topic_name}.deadletter
Schema subject	cx.{app_id}.{namespace}.{topic_name}.{message_type}-value

Messaging resources are provisioned through lifecycle deployment. Topics and schemas are defined in repository files, and DLQ topics are created automatically. Topic owners can grant producer or consumer access to other applications. Consumer grants can constrain by consumer group. This becomes Kafka ACL enforcement at runtime.

SDK language support:

SDK	Distinguishing traits
Python	Context manager friendly, auto auth, schema validation, DLQ support
Go	Functional options, strong auth and TLS handling, single-message poll model
Java	Batch-based poll model, similar auth and schema abstractions

Messaging security pattern: SDK starts with service credentials; gateway validates credentials and injects X-AuthZ JWT; orchestrator returns Kafka bootstrap servers, auth token, and allowed schemas; Kafka uses OAuth bearer auth with automatic refresh.

Messaging is both an application-enablement service and the bridge for ETL notifications and event-driven architecture, making it relevant to both application workflows and platform workflow coordination.

Secrets Manager

Secrets Manager is the shared secure storage service for credentials and secret material. It reduces the use of plaintext configuration in YAML or relational storage.

Capability	Description
Create secret	Store new arbitrary secret data
Update secret	Rotate or change secret value without recreation
Retrieve metadata	Inspect secret record and access history
Retrieve value	Fetch encrypted secret value
Share secrets	Allow multiple apps on the same developer account to use one secret
Delete secret	Remove outdated or unused secret
Usage monitoring	Track last-read metadata

REST methods:

Method	Endpoint	Purpose
GET	/secrets	List secrets
POST	/secrets	Create secret
GET	/secrets/{id}	Retrieve metadata
GET	/secrets/{id}/value	Retrieve secret value
PUT	/secrets/{id}/value	Update secret value
DELETE	/secrets/{id}	Delete secret

Centralized encrypted storage reduces secret sprawl, shared service integration supports runtime retrieval, and the auditing capability improves compliance posture. A common runtime pattern maps application secrets from external stores or platform secret references into environment variables. Messaging and AI SDKs both show this style of pattern in their deployment examples.

Sonic subteam owns Secret Manager within Common Services Group. [See cx-engineering.md -> Sonic subteam]

Audit Logs

Audit Logs centralize tracking of user actions and system events for compliance, troubleshooting, and monitoring. Access is limited to platform administrators. Current limitation: logging is not universally automatic, and services may need to call the audit endpoint explicitly.

Field	Meaning
Timestamp	UTC event time
Log Type	Login, System, Management
Reporting Service	UUID of reporting service
Log Level	Informational, Warning, Error
Activity Type	Short action descriptor
User	User object information
Affected Entity	Resource identifier
Action	Access, Approve, Create, Update, Delete, Deny, Execute, Notify, Revoke, Export
Message	Full event context
Error Code	Internal classification
Metadata	Extra contextual JSON
Account	Tenant or account identifier
IP Address	Origin address

Joli subteam owns Audit Logs within Common Services Group. [See cx-engineering.md -> Joli subteam]

Email Notification Service

Email Notification Service supports dynamic templates, bulk sending, history search, and auditability. It uses predefined templates with payload-driven fields and is important for workflow completion notices, reports, and customer-facing or operator-facing communication. Cortex subteam owns this service within Common Services Group.

In-App Notifications

In-App Notifications provide centralized role-based notification delivery in the user interface. They support notifications to users, lists of users, tenants, or tenant-user combinations. Content types span tenant inventory, security advisories, cases, contracts, subscriptions, and related operational subjects. Retention is 30 days. Users can mark items read or unread. Joli subteam owns In-App Notifications within Common Services Group.

Knowledge Store

Knowledge Store is a centralized object store for versioned JSON or YAML objects validated against registered schemas. It stores structured state, preferences, layouts, policy-like objects, and platform schema records.

Capability	Description
Schema registry	Register and version schemas
Instance storage	Create account, user, app, or platform scoped instances
Context resolution	User to account to application to platform priority
Version retention	Keep recent schema and instance versions

Cortex subteam owns Knowledge Store within Common Services Group.

Outbound Integrations

Outbound Integrations provide a central catalog and installation flow for third-party collaboration, ticketing, and workflow tools. The design intent is centralized governance and reduced manual integration effort.

Common services executive interpretation

Common services are the connective tissue of Cisco IQ. They are the platform services most application teams will touch first and most often. They explain why Cisco IQ can scale as a shared platform across many product-like user experiences without every application team independently solving identity, notifications, data movement, and operational concerns. Common Services and Data Fabric adoption are explicit dependencies for new applications, making this layer a prerequisite for Professional Services tooling such as AVF as well as Support Services experiences.