AI Framework
What the AI Framework is

AI Framework is Cisco IQ's shared AI and machine learning enablement layer. It gives application teams a standard way to consume model serving, retrieval, training, experimentation, evaluation, and observability capabilities. It is explicitly designed to support both traditional machine learning and generative AI workloads.

AI Framework -- Cross-domain connections: Built by: Shubha Pant org (VP Data and AI/ML, CX Engineering). Product direction owned by: Vikram Rao (CXPM Platform and Tools). Powers: TAC AI Assistant, CX Assistant for Renewals and Adoption, SaC AI Assistant. Includes: A2A and MCP agentic frameworks, model serving, RAG, evaluation/observability (LangSmith). Runs on: Cisco IQ. [See cx-engineering.md -> AI Framework section; cx-pm-and-product-strategy.md -> Vikram Rao section; service-portfolio.md -> support offer AI tooling]

Why it matters
Many CX use cases now depend on AI-enabled workflows.
Without a shared framework, each application would need to solve model hosting, retrieval, prompt experimentation, and tracing independently.
AI Framework centralizes those tasks and makes them reusable.
Instead of each application team building an isolated assistant stack, Cisco IQ provides common services for model use, tool invocation, retrieval, experimentation, and governance.
AI Framework value proposition
Benefit	Explanation
Efficiency improvement	Faster iteration, testing, and deployment of AI applications
Cost savings	Shared tooling and infrastructure instead of app-by-app stacks
Risk reduction	Reusable models, prompts, and retrieval configurations reduce inconsistency
Accelerated innovation	Common experiment and comparison workflows accelerate learning
Scalability	Shared hosting and registry patterns support wider adoption
Privacy support	On-prem infrastructure support allows handling of sensitive data
AI Framework capability map
Capability	What it does
Model Serving	Hosts models for inference, embeddings, and runtime execution
Model Catalog or Model Registry	Searchable model inventory with metadata and versioning
Retrieval-as-a-Service	Abstracts vector or keyword retrieval for grounded responses
Prompt Engineering Experiments	Interactive prompt and model evaluation workspace
Training-as-a-Service	Fine-tuning and model training on Cisco infrastructure
Experiment Tracking	Compare and manage experiment runs and metrics
Evaluation Service	Standardized model assessment against labeled datasets
AI Observability	Flow-level telemetry using LangSmith
Supported model classes
Foundation models.
Pre-trained models.
Fine-tuned models.
User-trained models.
Supported foundation model examples
Model	Provider	Documented usage orientation
all-MiniLM	Ollama	Semantic search and sentence similarity
Bert	Google	Language understanding
DistilBERT	Hugging Face	Lightweight language understanding
gpt-oss	OpenAI community-driven open source implementation	GPT-style generation
Llama	Meta	General reasoning and efficiency
Magistral	Mistral AI	Reasoning and multilingual tasks
Mistral	Mistral AI	High-performance open-weight model
mxbai	Ollama	Open-source performance-focused model suite
nomic	Ollama	Embedding model
Phi-4	Microsoft	Small Language Model (SLM) for reasoning
AI model strategy
The AI Framework supports a mix of model types rather than a single preferred model family.
The Retrieval-as-a-Service capability abstracts Retrieval-Augmented Generation (RAG) pipelines, coupling context retrieval with language models to ground responses.
Phi-4 is classified as a Small Language Model (SLM) optimized for compute-constrained environments. This directly supports testing whether Assessments and Cisco IQ assistant experiences can operate adequately in SLM mode for on-prem or air-gapped deployments.
The platform is building a model-agnostic service layer rather than a single-model architecture.
Platform integration model
The framework is accessible through the Cisco IQ UI and the AI Framework Python SDK.
UI access lives under Data and AI Lab.
SDK access lives in application code and is authenticated using service credentials.
Environment endpoints
Environment	Base host
dev	https://dev.cxp.cisco.com/ai-framework/ai-platform-hq/
nprd	https://nprd.cxp.cisco.com/ai-framework/ai-platform-hq/
prod	https://prod.cxp.cisco.com/ai-framework/ai-platform-hq/
Model Serving

Model Serving provides the runtime inference layer. It supports model loading and unloading. It supports real-time and asynchronous patterns. It supports constrained decoding through Triton Inference Server references in the documentation. It integrates with the model registry and configuration management.

Model Serving app-consumption pattern
Pattern	Description
Chat completion	App sends structured chat request to serving API
Embeddings	App requests embeddings for account-scoped content
Async retrieval	App submits inference and polls by correlation ID
Service-credential auth	Calls use application service credentials, not ad hoc secrets
Model Catalog or Registry

The model catalog is the searchable inventory of models. It stores metadata, descriptions, versions, release notes, intended uses, and limitations. It is tightly integrated with serving, training, and experiments.

Retrieval-as-a-Service

Retrieval-as-a-Service abstracts retrieval-augmented generation patterns. It couples vector or keyword retrieval with model inference. It supports document collections and collection management through the VectorDB SDK. It provides a shared path for grounded application responses.

Prompt Engineering Experiments

This is the interactive workspace for prompt design and iterative testing. It supports changes to temperature, top-p, top-k, max tokens, collection attachment, and side-by-side comparison. It lets teams compare alternative prompts or model settings before hardening them into product behavior.

Training-as-a-Service

Training-as-a-Service supports fine-tuning or model training. The documented recipes cover generative and classification tasks. The service integrates with the model catalog and experiment tracking.

Experiment Tracking
Tracks experiments across projects.
Makes metrics visible.
Supports ranking and comparison.
Creates a path from experiment to promoted model.
Evaluation Service
Standardizes model evaluation against labeled data.
Supports multi-class and multi-label scenarios.
Helps teams compare models and select better-performing configurations.
AI observability

The framework uses LangSmith for detailed, flow-level telemetry. LangSmith captures prompt executions and model interactions at the flow level, providing observability specific to model and prompt interactions rather than generic application logging. This matters because agentic and prompt-based workflows can fail in ways ordinary logs do not fully explain. Note: the current AI Framework supports model serving, experiments, observability, and retrieval. Full native agent authoring is not yet available. Teams use LangGraph as an interim pattern pending AI Marketplace.

LangSmith -- Cross-domain connections: AI observability for prompt/model flow telemetry in AI Framework. Owned by: Shubha Pant org (CX Engineering). Connects to: cx-engineering AI section. All AI-enabled Cisco IQ applications using the framework benefit from LangSmith-based prompt and model flow telemetry.

LangGraph -- Cross-domain connections: Interim agent authoring pattern pending AI Marketplace. Connects to: cx-engineering AI section, glossary. Teams using LangGraph for agent authoring are expected to migrate to the AI Marketplace pattern when it is available (AI Marketplace migration is a P2 technical debt item in Q4 FY26).

AI Framework SDK components
SDK library	Primary purpose
ai_framework_sdk.py	Entry point that initializes service-specific clients
serving_sdk.py	Model Serving access
model_registry_sdk.py	Model registry access
training_sdk.py	Training access
vectordb_sdk.py	Retrieval and collection operations
experiment_tracking_sdk.py	Experiment tracking access
How applications consume AI services
Step	Application pattern
1	App obtains service credentials during registration or secret mapping
2	App initializes AI Framework client with target environment URL
3	App calls serving, registry, retrieval, or training services
4	App handles async result polling where needed
5	App or platform UI uses experiment and observability layers to improve results
AI integration patterns
Direct inference in backend services.
Retrieval-augmented response generation.
Prompt experimentation before production use.
Model registry lookup plus controlled selection.
AI assistant front-ends backed by shared services.
UI-based AI usage
Users can browse the model catalog.
They can inspect model cards and instructions.
They can create training or prompt-engineering experiments.
They can compare experiments and review leaderboard-style metrics.
SDK-based AI usage
Backend services can embed the SDK directly.
The SDK abstracts connection, authentication, and common request structures.
This is the primary application-integration model for production logic.
Agent and MCP convergence

Cisco IQ is becoming a common runtime for multiple AI assistant motions rather than embedding isolated assistant features. AI Assistant for Support capabilities are being exposed as Model Context Protocol (MCP) tools inside Cisco IQ. AI Assistant for TAC Engineers includes case workflow support, file analysis, customer sentiment cues, and Cisco IQ troubleshooting sub-agents. Shared architecture across TAC, Cisco Managed Services (CMS), and Cisco IQ includes Agent-to-Agent (A2A) and MCP patterns, indicating deliberate convergence rather than separate assistant stacks. This convergence shifts Cisco IQ from simply embedding AI features into a broader control plane for CX assistants, tools, and workflows.

Cisco Managed Services (CMS) -- Cross-domain connections: Managed services offer family (ScienceLogic, Splunk, ServiceNow workflows). Increasingly based on Cisco IQ components with shared A2A/MCP architecture. CXPM owner: [TBD]. Part of the Professional Services family (user-verified 2026-04-21); commercial vehicle within the PS frame is [TBD]. [See service-portfolio.md -> CMS section; cx-pm-and-product-strategy.md]

AI Framework in Cisco IQ roadmap context
The roadmap shows AI Framework expanding into agent marketplace and agent hosting.
Support for A2A (Agent-to-Agent) and MCP (Model Context Protocol) toolkits is a committed roadmap direction.
Third-party model access (OpenAI and Gemini) is a roadmap item pending legal and privacy resolution.
Prompt registry and prompt streaming create reusable prompt infrastructure.
Shared AI tool registration for platform APIs is on the roadmap.
Q4 FY26 commitments include: SLM on-prem support, observability on-prem, rate limiting on-prem, MCP and A2A support for agentic framework, Guardrails (AI Defense) integration, and embedding chunking auto-split.
AI Marketplace migration (from the current LangGraph interim pattern) is a P2 technical debt item in Q4 FY26.
Assistant consolidation roadmap
Roadmap theme	Evidence-backed direction
Assistant consolidation	Existing renewals and Cisco IQ assistants move onto the platform AI framework
Tool standardization	A2A and MCP support becomes part of the framework toolkit
Model flexibility	Open-source and community model variants are already in catalog; commercial API access to third-party models such as OpenAI and Gemini is a roadmap item pending legal and privacy resolution
Shared prompt assets	Prompt registry and prompt streaming create reusable prompt infrastructure
Agent operations	Agent marketplace and agent hosting support more scalable deployment
Quality and governance	Experiment tracking, evaluation, and observability provide measurable control
Current maturity reading
Area	Maturity signal
Model serving and registry	Strongly documented and productized
Retrieval and experimentation	Strongly documented and demonstrable
Agent marketplace	Emerging and still evolving
Third-party model support	Planned or in-progress rather than fully baseline
On-prem privacy support	Explicit strategic advantage
Privacy and deployment model

A key stated advantage is the ability to use highly sensitive data on Cisco on-prem infrastructure. This is strategically important for regulated support, internal workflows, and customers with strict data-handling rules.

AI Framework and Cisco IQ apps
Ask AI and Cisco IQ assistant experiences are obvious consumers.
Support workflows increasingly consume AI features through Cisco IQ integration rather than separate standalone experiences.
The platform also supports agentic workflows for support case creation, troubleshooting, sentiment, and recommendations.
AI Framework and CX offer enablement
AI Framework is not the offer by itself.
It is the shared enablement layer that lets multiple offers add AI-assisted value without each offer team building its own inference and retrieval stack.
CX Product Management (CXPM) can specify AI-enabled service experiences, but Cisco IQ provides the common framework needed to implement them repeatedly.
CX Engineering uses the platform AI stack to reduce duplicate assistant development and to apply common governance across apps.
CX Centers and delivery teams benefit when support and workflow automation features surface through Cisco IQ rather than through disconnected tools.
Ownership

Shubha Pant (VP, Data and AI/ML) leads the AI engineering dimension of the platform stack. Her team oversees model design and evaluation frameworks and provides internal AI consulting and incubation. In Cisco IQ terms, the AI stack is not only a product feature set. It is also an internal platform capability used by multiple engineering teams building customer-facing and operator-facing workflows.

Shubha Pant -- Cross-domain connections: Connects to: AI model/agent frameworks, A2A, MCP (AI incubation) -> Cisco IQ AI Framework -> CX Assistant for Renewals and Adoption (Lavanya Gopalakrishnan / CS) + RRA AI tools (Emma Carpenter). Product counterpart: Vikram Rao (VP CXPM Platform and Tools). Team includes Ram Jayaram (Renewals/Adoption AI) and Ullie Versavel (Support guidance AI). Reports to: Bhaskar Jayakrishnan (SVP CX Engineering). [See cx-engineering.md -> Shubha Pant section; cx-org-structure.md -> Lavanya Gopalakrishnan and Emma Carpenter sections]

Important limitations and gaps
Topic	Current state
Agent creation directly inside framework	Not yet positioned as a full direct agent authoring platform
Full marketplace maturity	Still evolving
Exact model availability over time	Subject to platform updates and requests
Universal prompt streaming standard	Mentioned in roadmap, not fully baseline in docs
AI Framework executive interpretation

AI Framework should be treated as the platform's common AI utility layer. Its strategic contribution is leverage: it lets many Cisco IQ applications ship AI-enabled experiences with shared controls, shared observability, and shared model infrastructure. The convergence of A2A and MCP patterns into the framework is strategically significant because it shifts Cisco IQ from a feature-embedding surface into a full control plane for CX assistants, tools, and agentic workflows.

App Lifecycle
Why the app lifecycle matters
The app lifecycle is how Cisco IQ turns platform standards into repeatable delivery.
It governs the journey from repository setup to registered application to live deployment.
Three major lifecycle phases
Phase	Purpose
CI/CD infrastructure setup	Prepare repository and pipeline
Platform registration	Register platform schemas and service relationships
Application deployment	Build and deploy application code to runtime
Canonical lifecycle order
Step	Description
0	Verify prerequisites and access
1	Configure CI/CD
2	Register application through Lifecycle CLI
3	Deploy platform configurations
4	Deploy application code
5	Monitor status and maintain application
Lifecycle CLI role

Lifecycle CLI (cx-cli) creates the lifecycle/ folder. It initializes application metadata. It creates selected core-service folders. It validates local configurations. It registers application metadata and application UUID. It deploys platform-facing schemas.

Lifecycle CLI (cx-cli) -- Cross-domain connections: Platform registration and config deployment tool. Creates lifecycle/ folder with IAM/BAQS/data_fabric/open_api/lifecycle_envs subfolders. Connects to: cx-engineering developer workflow. Used by all development teams onboarding to Cisco IQ. Bridges the gap between repository setup and live platform registration. [See cx-engineering.md -> developer workflow section; ## Developer Experience in iq-developer-experience.md]

Files created by lifecycle init
File or folder	Purpose
lifecycle_config.yaml	Application metadata, services, UUID
lifecycle/iam	IAM schemas
lifecycle/baqs	BAQS definitions
lifecycle/data_fabric	Data Fabric resources
lifecycle/open_api	API specifications
lifecycle/lifecycle_envs	Environment-specific variables
Registration behavior
Registration creates the application record.
It assigns required service roles.
It generates service account credentials.
It updates lifecycle_config.yaml with the application UUID.
Multi-region registration behavior
Non-production (nprd) and production (prod) registrations create regional credentials for us-west-2 (usw2), eu-central-1 (euc1), and ap-southeast-2 (apse2).
If one region fails, the CLI rolls back successful registrations.
This reflects that the platform treats multi-region consistency as a first-class concern.
Deployment behavior for platform configuration
cx-cli deploy run validates core service schemas.
Successful validation leads to deployment.
Failure in any selected core service causes cancellation behavior.
Deployed artifacts are stored centrally in Knowledge Store for versioning.
Deployment status vocabulary
Status	Meaning
Pending Validation	Waiting for validation
Validation In Progress	Service validating schema
Validation Succeeded	Service accepted configuration
Validation Failed	Service rejected configuration
Pending Deployment	Waiting to deploy
Deployment In Progress	Applying configuration
Deployment Done	Successful deployment
Deployment Failed	Deployment execution failed
Developer Studio

Developer Studio is the application-facing lifecycle status UI. It shows registered applications, deployment history, current deployment details, and service-level status. It is an important bridge between CLI-oriented registration and UI-driven operations awareness.

Developer Studio -- Cross-domain connections: Application lifecycle status UI on Cisco IQ. Connects to: cx-engineering developer experience section. Provides UI visibility into registered apps, deployment history, and per-service status. Key operations awareness tool for all teams building on Cisco IQ. [See cx-engineering.md -> developer experience section]

Application status model
Status	Meaning
Registered	Metadata registered but no code deployed
Deployed	Application is healthy and live
Partially Successful	Some deployment elements succeeded, others failed
Health check expectations
Applications are expected to expose a /health endpoint.
Readiness and liveness probes are recommended.
Health endpoints are part of deployment verification.
Platform versus application deployment distinction
Dimension	Platform configuration deployment	Application code deployment
What moves	IAM, BAQS, Data Fabric, OpenAPI schemas	Dockerized application code
Trigger	Lifecycle CLI	Git push and GitHub Actions
Frequency	When lifecycle assets change	On every relevant code push
Destination	Platform services	EKS workloads and application runtime

GitHub Actions -- Cross-domain connections: Primary CI/CD build entry point for Cisco IQ application code deployments. CXEPI org controlled; pipeline workflows: cxp-sbx-eks-fast-track-deploy.yml and cxp-eks-service-deploy.yml. Connects to: cx-engineering SRE/developer platform section. [See cx-engineering.md -> SRE CI/CD section; ## Ownership and SRE Operating Model in iq-ownership-sre.md]

CloudBees CDRO (Continuous Delivery/Release Orchestration) -- Cross-domain connections: Release orchestration for nprd/prod environments; approval gates and audit trail; Terragrunt coordination. Owned by: SRE (Ran Ilany org). Connects to: cx-engineering SRE section. CDRO sits above ArgoCD in the release approval chain. [See cx-engineering.md -> SRE section; ## SRE role and objectives in iq-ownership-sre.md]

Why this distinction matters to leaders
It allows governance-heavy platform changes to be versioned and reviewed distinctly from ordinary code iteration.
It lowers the risk that policy changes and code changes become hopelessly entangled.
Why this distinction matters to engineers
Teams know when to rerun lifecycle deployment and when to push code only.
It reduces unnecessary work.
It makes deployment debugging more targeted.
First deployment pattern
After registration, application teams add source code, Dockerfile, and tests.
The CI/CD pipeline then builds and deploys the workload.
This is the handoff point from platform setup to application execution.
Common lifecycle failure points
Failure point	Typical issue
init	Tooling or repository setup issue
register	Invalid or missing credentials, role mismatch
deploy	Schema validation errors, environment variable mismatch
first deployment	Missing Dockerfile, missing health endpoint, runtime crash
Lifecycle executive interpretation

The lifecycle model is one of Cisco IQ's strongest institutionalizing mechanisms. It forces application teams to declare platform dependencies explicitly and keeps those declarations versioned and reviewable.