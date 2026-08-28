Developer Experience
Core developer promise

Cisco IQ promises that a developer can build business applications faster by reusing shared services and following a documented onboarding and deployment path.

Onboarding model
The platform documents a seven-step onboarding flow.
Initial setup is estimated at roughly 2 to 4 hours for first deployment to sandbox.
Developer onboarding steps
Step	Outcome
Access setup	GitHub and platform access established
GitHub Actions enablement	Repo allowed to run workflows
CI/CD setup	Pipeline files committed
Artifactory setup	Language package access enabled as needed
Production deployment prep	Approval groups and params defined
Local development setup	Local machine tooling ready
Platform services integration	Shared platform capabilities wired into app
Required developer tools
Tool	Purpose
Python 3.9+	Lifecycle tooling and many app workflows
Git CLI	Version control
Docker or Podman	Local container development
GitHub access	Repo and PR workflow
AWS CLI	Cloud and cluster access
kubectl	Kubernetes debugging
Local tooling and environment helpers
cx-cli for lifecycle registration and deployment.
runetl and local ETL engine setup for Data Fabric.
JFrog-based package installation for private dependencies.
Podman guidance for Mac and WSL2.
isduovalid.sh helper for AWS credential freshness with Duo SSO workflows.
JFrog and package ecosystem
Artifact type	Typical use
Python packages	AI SDKs, message SDK, validators
Go modules	Message SDK and private platform libraries
Maven artifacts	Java message SDK and other Java dependencies
NPM packages	Node packages and front-end dependencies
Developer Studio as experience layer
Developer Studio is the platform control dashboard for application teams.
Developers can see registered applications, inspect deployment history, and check current deployment status per core service.
Data and AI Lab as experience layer
Data and AI Lab is the main UI surface for Data Fabric and AI Framework interaction.
It provides a discoverable working surface for connectors, pipelines, models, and experiments.
Developer experience with Data Fabric
Define models, tables, connectors, and ETL in version control.
Validate locally.
Deploy through lifecycle.
Monitor through pipeline tables, logs, and metrics.
Developer experience with AI Framework
Use the model catalog to discover models.
Use the UI workspace for prompt or training experiments.
Use the SDK for code-level integration.
Use LangSmith-backed observability for AI behavior analysis.
Local ETL development pattern
Data Fabric supports local development using the adapter framework and runetl.
ETL logic can therefore be tested before being fully deployed into the platform environment.
Support resources for developers
Resource	Value
Cisco IQ Academy	Recorded enablement sessions and demos
Quick Reference	Commands, links, environment details
FAQ	Practical platform Q&A
Ask CX Platform Webex	Interactive support community
SRE Service Desk	Operational support escalation
Cisco IQ Academy signals
Academy sessions show where the platform spends enablement energy.
Topics include account access, application build, roles and permissions, data modeling, ETL, BAQS, UI, AI marketplace, and infrastructure and CI/CD.
That breadth is a useful indicator of the platform's expected capability surface.
Representative Academy sessions
AI Experimentation
Getting started - Account and Access
How to build an Application on Cisco IQ?
Data Modeling and Data Stores
Build, Test, and Deploy ETL Pipelines
BAQS
UI Framework
BAQS - Data Authorization
User Mutable Data
AI Marketplace (Phase 1)
Infra Services and CI/CD
Smart Data Fabric
Building solution packages with iqdev
ETL Chaining and Micro-Batch Support
Developer best practices explicitly called out
Never commit secrets.
Use vault or secret services for sensitive configuration.
Keep dependencies current.
Test in sandbox before nprd.
Review deployment plans before approvals.
Monitor deployments through notifications and dashboards.
Developer pain points implied by the corpus
Pain point	Reading
Access sprawl	Many groups, roles, and approvals are needed
Private dependency setup	JFrog config is required across several languages
Platform-versus-app distinction	New teams can easily confuse lifecycle and code deployment
Brownfield migration	Multiple documents note that migration from existing tools can be challenging
On-prem parity	Some workflows differ from SaaS norms
Developer experience for Windows-heavy environments
Cisco documents a strong WSL2-based approach.
It standardizes on winget, Windows Terminal, Debian WSL2, and browser-assisted Duo SSO.
Podman is the recommended lightweight container tool across Mac and WSL2.
Developer experience for authentication and cloud access
Duo SSO is central for AWS CLI workflows.
isduovalid.sh is documented as a practical helper.
Many debugging and deployment tasks depend on short-lived credentials, which makes credential freshness tooling relevant in practice.
Developer experience executive interpretation

Cisco IQ's developer experience is stronger than a simple documentation portal. It includes tooling, pattern libraries, UI surfaces, internal package ecosystems, training content, and support channels. The tradeoff is that it remains an enterprise platform, so access and setup are non-trivial.

For a new developer or CX engineer, the practical takeaway is: Cisco IQ provides a complete on-ramp from local machine setup through to production deployment, but the access and configuration steps require deliberate effort. The Developer Studio and Data and AI Lab surfaces give visibility into platform state once onboarded. Academy content provides a structured enablement path spanning the full capability surface.

Infrastructure and Service Requests
Infrastructure footprint

Cisco IQ runs primarily on Amazon Web Services (AWS) in the documented SaaS model. Infrastructure is provisioned per environment-region pair. VPCs, Elastic Kubernetes Service (EKS), database services, and shared resources are consistently provisioned through Infrastructure-as-Code.

Environment and account map
Environment	Account name	Account ID	Regions
dev	cx-platform-dev	361769598815	us-west-2
nprd	cx-platform-nprd	713881804551	us-west-2, eu-central-1, ap-southeast-2
prod	cx-platform-prod	047719623103	us-west-2, eu-central-1, ap-southeast-2
shared services	cx-shared-services	058264500729	primarily us-west-2 for registry patterns
Base infrastructure components
Component	Role
VPC	Network isolation and secure hosting
EKS	Container orchestration
RDS Aurora PostgreSQL	Shared relational state and application databases
S3	Object storage, artifacts, data lakehouse
ECR	Images and Helm charts
OpenSearch	Search and analytics
Secrets Manager	Infrastructure and app secret storage
Systems Manager Parameter Store	Parameter storage and infra references
Shared services inside EKS
Service	Role
Karpenter	Node autoscaling
KEDA	Event-Driven Autoscaling
APISIX	API gateway
RabbitMQ	Async broker for selected patterns
ArgoCD	GitOps deployment
Infrastructure design themes
Environment isolation is strict.
Multi-AZ is the norm for critical resources.
Regional deployment targets matter for compliance and customer locality.
Infrastructure is managed in cxp-infra with Terraform and Terragrunt patterns.
Data isolation and compliance
Environments must not share data.
Production data must not be used in lower environments.
Regions are also part of compliance thinking, especially EU and APAC.
Product managers and team leads must confirm if an app has special regional requirements.
Access model for infrastructure teams and developers
Role	Typical usage
AWS-CXP-PlatformEng-Developer	Dev and nprd developer access
AWS-CXP-PlatformEng-nprd-Readonly	Dev and nprd read-only
AWS-CXP-PlatformEng-prod-ReadOnly	Prod read-only
AWS-CXP-Sandbox-Admin	Sandbox experimentation
cxp-automation-readonly	Cross-account read-only and ECR access
Kubernetes access model
kubectl access depends on AWS access plus kubeconfig setup.
Cluster contexts map per environment and region.
Namespace-based isolation is used for tracks and services.
PostgreSQL access model
Aurora PostgreSQL clusters exist per environment and region.
Writer and reader endpoints are documented separately.
Debug access is typically through an SRE debug pod inside the VPC.
Credentials come from Secrets Manager.
Artifact and registry architecture
Artifact	Registry
Docker images	AWS ECR
Helm charts	AWS ECR, Artifactory legacy for selected flows
Maven packages	Artifactory
NPM packages	Artifactory
Terraform modules	Artifactory
S3 cross-region replication

The platform documents standardized cross-region S3 replication patterns. It uses Terragrunt, SSM-stored KMS ARNs, and dedicated IAM replication roles and policies. This matters for data durability, region support, and some workload-specific flows.

Service requests and support channels
Developers use the CX Platform Service Desk for GitHub Actions enablement and platform service onboarding actions.
SRE service requests are the path for infrastructure, CI/CD, and operational support when self-service stops.
Common service-request scenarios
Request type	Why a team opens it
GitHub onboarding request	Enable Actions for repo
SRE support request	Resolve deployment or infra issue
Feature request	Request new platform capability
Access request	Get OneAccess, MYID, or Splunk access
Platform capability request process

The Contribute and Extend material shows a structured Jira-based request process. This is important because Cisco IQ is still evolving. New storage, common service, AI, or connector requirements are expected to go through product and engineering review, not ad hoc platform customization.

Infrastructure executive interpretation

Cisco IQ infrastructure is intentionally standardized. The environment and account structure, access roles, registry patterns, and S3 replication models are all managed as first-class platform concerns rather than left to individual application teams. The stronger the platform grows, the more successful teams will be if they work with those patterns instead of around them.