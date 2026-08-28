Test Methodology and Engineering Quality
Why quality matters differently in CXE

CXE software is often directly tied to service outcomes. A defect can slow a seller, mislead a support engineer, block a customer onboarding, or impair a professional services engagement. That means quality is not just engineering hygiene. It is service economics and customer trust.

Test methodology workbook lens

The CXE software asset test methodology workbook explicitly organizes quality and accountability by leader area. The six visible tabs map to Ran Ilany, Richard Froom, Chris Dexter, Manish Jain, Sastry Kuchimanchi, and Shubha Pant. That is a useful summary of where engineering quality work is concentrated.

Leader	Quality focus area
Ran Ilany	SRE performance and infrastructure plus platform core services such as Data Fabric, AI framework, IAM, BAQS, and common services
Richard Froom	AVF, CXTM, on-premises platform management, Data Fabric on-premises, CAF, and field delivery services
Chris Dexter	Cisco IQ SaaS and on-premises assets, connector, assessments, and CX AI Assistant tracks
Manish Jain	App runtime, Script Manager, LLM Proxy, Scheduler, migration automation
Sastry Kuchimanchi	SLAM, digital requirements and documents sharing, documentation automation, delivery intelligence, learning app, PS assistant
Shubha Pant	Evaluation methods such as LLM as a judge for security assessment and other AI use cases
Common quality patterns across CXE
Pattern	Why CXE uses it
Unified end-to-end testing	Platform and app changes cross boundaries constantly
Performance testing at realistic scale	Cisco IQ and connector flows depend on device volume and concurrency
Observability by default	Distributed systems and shared services need traceability
Automated CI/CD gates	Multiple teams ship on the same platform
On-premises automation pipelines	Customer premise releases must be reproducible and auditable
API compliance scanning	Platform reuse depends on clean interfaces
Security and CSDL gates	Sensitive customer data and enterprise deployment models require it
Model evaluation	AI features need trust, correctness, and governance before exposure
Platform quality work under Ran Ilany and SRE
Performance testing examples
Completed end-to-end testing plans for the Cisco IQ solution, including connector, platform, SaaS, and on-premises flows.
Early detection of performance issues is a stated outcome.
Reported SaaS performance signals included scale points at 10,000 devices, 150,000 devices, and 550,000 devices.
Reported service level targets included UI under 4 seconds for 95 percent of hits and API under 3 seconds for 95 percent of calls.
On-premises targets included asset app and risk app testing at defined workload levels.
Reliability operations examples
24x7 operations were established for CXP and Cisco IQ SaaS.
Incident and problem management are formalized.
Proactive monitoring and service-to-infrastructure mapping are in place.
Average availability metrics were being tracked for platform and Cisco IQ.
The SRE team explicitly calls for a coordinated release strategy for infrastructure changes based on outage learnings.
Observability examples
Telemetry is integrated into core platform components and third-party services.
Flows can be traced from gateway through microservices to BAQS queries.
Availability dashboards and status page work increase trust and transparency.
Observability is treated as a platform feature, not an afterthought.
Application quality work in UI and app teams
Polarity automation testing
The UI organization built centralized automation for Polarity components and assets app use cases.
More than 500 test cases were developed.
The work surfaced regression bugs and product inconsistencies.
More than 20 bugs were filed from that effort.
UX consistency is part of the platform promise and this work directly supports it.
Application runtime quality

The application runtime work under Manish Jain is heavily test-oriented.

Component	Test coverage signal
LLM Proxy	About 93 percent overall test coverage
Scheduler	More than 95 percent overall test coverage
Script Manager	More than 80 percent overall test coverage

These are enabling services that other apps depend on, which makes their coverage levels significant.

On-premises release quality under Richard Froom
What quality means in on-premises programs

On-premises release quality encompasses secure packaging, repeatable deployment, hypervisor compatibility, upgrade reliability, air-gapped support, application lifecycle control, and customer premise security posture.

Examples from the current work
Support validated for more than 80 software bill of materials packages in air-gapped upgrade work.
13 gigabyte bundles upgraded successfully within approximately 1 to 2 hours.
Compatibility verified across air-gapped and assist modes.
Reusable image signing and bundling framework built for apps, intellectual capital, and upgrade bundles.
Artifact standardization moved packages toward tar.zstd format.
App manager exposed lifecycle operations including upload, install, start, stop, resize, diagnose, health, uninstall, retry, upgrade, jobs, and logs.
Deployment pipelines automate OVA creation, app deployment, regression workflows, and pull request validation.
What this means

On-premises quality work is closer to product engineering than to a simple packaging exercise. It includes supply chain controls, lifecycle controls, multi-hypervisor concerns, and automated regression. This is a significant part of why Cisco IQ can be credible for regulated customers.

CXTM and AVF quality approach

Validation tooling must be trusted by delivery engineers and customers. AI-driven test plan generation is being introduced through controlled beta rather than broad release. Cisco Secure Development Lifecycle (CSDL) compliance is called out as a planned readiness step. AVF quality gating includes functional, performance, sanity, and EFT readiness targets. The QBR explicitly names testing strategy and automation as a dependency and commitment for Automated Validation Framework (AVF) on Cisco IQ. This is appropriate because validation automation directly influences customer production risk.

For context on the scale of the tooling being migrated and extended, CX Test Automation Manager (CXTM) currently operates at significant scale.

CXTM scale metric	Level
Active projects annually	2,600 plus
Distinct test cases	40,000 plus
Automated test runs to date	700,000 plus
Curated reusable test cases	900 plus

That accumulated scale of reusable intellectual capital is what AVF must absorb and extend.

SaC quality approach
CAF (Common Automation Framework) enhancements maintained CSDL compliance.
Intellectual property protection is treated as part of delivery quality for partner use.
Air-gapped deployment time reduction is a quality-of-operations outcome, not just a speed outcome.
NaC API is targeting standalone CSDL compliance.
SaC AI Assistant depends on automated documentation ingestion so responses stay current with release changes.
AI quality is not only model quality. It is also source freshness and workflow context quality.
AI quality and evaluation under Shubha Pant
Why AI evaluation is a first-class concern

AI outputs can affect support actions, security explanations, test recommendations, and delivery decisions. CXE therefore invests in evaluation services and domain-tuned measurement methods. The goal is to validate responsibly before production deployment. Shubha Pant, VP, Data and AI/ML, leads this workstream.

Examples of AI quality signals
AI capability	Quality signal
Intelligence on Edge	Explanation quality reported at about 92 percent of GPT 4.1 on judge metrics
Agent Evaluation Service	In production and used by many teams for accuracy, synthetic data, and continuous learning
Customer Intent Extraction	Mean faithfulness around 0.93 and context reliability about 94 percent
AI Assisted Knowledge Management	Over 90 percent accuracy for technical feature extraction and technology or document type extraction
SLAM improvements	Precision around 90 percent, recall around 79 percent, F1 around 83 percent for comment generation examples
Methodology themes for AI quality
Synthetic data generation
SME verification
LLM as a judge
Precision, recall, F1
Faithfulness to ground truth
Continuous learning
A/B style testing
Human-in-the-loop validation
API and standards quality
API scanning tools were built for Cisco guideline compatibility with low false positives and good performance.
API scanning is being integrated into continuous integration.
Cisco IQ API standardization is a major program objective.
This matters because the app platform model only scales if APIs are predictable and machine readable.
Documentation and execution quality
Documentation is part of engineering quality in CXE, not an external afterthought.
Cisco IQ getting started guides, operations guides, release notes, and platform documentation are actively maintained.
Program charters align documentation with PMO workflows.
Jira dashboards and charter usage improve execution transparency.
AI-assisted documentation workflows are being used to accelerate content creation, conversion, and audit.
Representative quality and operations metrics
Metric	Current signal
Cases touched by AI in TAC engineer flow	About 95 percent
CSAT for AI-touched TAC engineer flow	About 92 percent
CSAT for fully automated cases	About 93 percent
AI-assisted plus AI-augmented support cases	More than 95 percent combined in reported mix
GenAI releases in Q2	20
Polarity UI automation tests	500 plus
Renewals assistant user sentiment	94 percent positive feedback
CXTM AI test plan generation impact	About 50 percent reduction in creation time
Quality implications for senior leaders
Platform work without testing discipline would create fragile dependencies across many apps.
AI work without evaluation would create trust risk.
On-premises work without release automation would create customer risk.
Delivery tooling without auditability would create service quality risk.
CXE is therefore investing in quality as a structural capability.