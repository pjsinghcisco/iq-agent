How This Connects
The short version
CXPM defines what service capability should exist.
CX Engineering (CXE) builds the software, data, automation, and AI needed to deliver it.
CX Delivery executes with the customer.
Cisco IQ is becoming the common runtime and experience layer where many of those capabilities surface.
The larger Cisco Customer Experience (CX) vision is personalized, proactive, and predictive customer interactions, and this is the operating chain that turns that vision into actual service motions.
Commercial packaging maps the resulting offers into vehicles such as Cisco Professional Services Subscription (formerly Lifecycle Services / LCS) or Cisco Professional Services Transactional (formerly Advanced Services Transactional / AS-T and Professional Services Transactional / PS-T), depending on the service motion.

Cross-domain connections -- CX Engineering (org) CXE is the engineering execution layer in the CXPM-CXE-Delivery chain. Bhaskar Jayakrishnan leads both CXE and CXPM (interim), compressing the handoff between offer definition and platform build into a single span of control. CXE connects to Cisco IQ (the platform under build), to CX Delivery (the consumers of CXE tooling), and to the theater and centers delivery organizations that run field and centralized execution. The org threads through nearly every cross-file entity in this knowledge base. [See cx-org-structure.md -> CX Engineering, cisco-iq-platform.md, key-people-directory.md -> Bhaskar Jayakrishnan]

Cross-domain connections -- CXPM (org) CXPM (Cisco CX Product Management) defines the offers that CXE builds tooling for. Under Bhaskar Jayakrishnan's interim leadership, the two orgs share a single executive, which means offer prioritization and engineering build decisions can align without formal cross-org negotiation. CXPM connects to service-portfolio.md (offer definitions), cx-pm-and-product-strategy.md (offer strategy and roadmap), and to the CXPM leaders -- Surbhi Kaul, Vikram Rao, Greg Leider, and others -- who interface directly with CXE teams. [See cx-pm-and-product-strategy.md -> CXPM org, cx-org-structure.md, key-people-directory.md -> Bhaskar Jayakrishnan]

Cross-domain connections -- CX Delivery (org) CX Delivery is the execution arm that consumes CXE tooling in customer engagements. It is organized into theaters (regional) and centers (centralized). CX Delivery is the end consumer of AVF, CAF, SaC AI Assistant, AFM, and other tools CXE builds. Delivery performance metrics -- CSAT, case velocity, project execution quality -- are the downstream signals CXE optimizes against. Wes Moss is named as a US delivery example for test and validation execution. [See cx-org-structure.md -> CX Delivery, service-portfolio.md -> delivery consumption, key-people-directory.md -> Wes Moss]

The people-to-accountability map
Person	Accountability signal
Bhaskar Jayakrishnan	Overall CXE strategy, platform and application build, interim CXPM leadership
Chris Dexter	Application engineering, support technology ecosystem, data foundation, Cisco IQ app layer
Ran Ilany	Platform infrastructure and services, Cisco IQ foundations, shared services
Richard Froom	Professional services tooling, AVF convergence, on-premises lifecycle, SaC tooling linkage
Ram Jayaram	Renewals and adoption AI capabilities
Ullie Versavel	Support automation, in-product guidance, guided workflows, contact center transitions
Koree Mires	TAC workflow AI, sentiment, support assistant, workflow integration
Shubha Pant	AI incubation, model evaluation, domain AI, specialized AI foundations
Smita Nambiar	Governance, resource planning, execution transparency, documentation operations
Greg Leider	SaC product management lead under CXPM
Radha Shastri, Patrick Pless, Mac Carr	Test and validation product management examples under CXPM
Wes Moss	US delivery example for test and validation execution

Cross-domain connections -- Bhaskar Jayakrishnan Bhaskar holds the dual role of SVP CX Engineering and interim CXPM leader, reporting to Liz Centoni (EVP/Chief CXO). This dual span compresses the offer-definition-to-platform-build handoff into a single executive. Every CXE leader (Ran Ilany, Chris Dexter, Richard Froom, Shubha Pant, Smita Nambiar, David White) reports to Bhaskar, as do the CXPM leaders (Surbhi Kaul, Vikram Rao, Evan Parthenis, Dan McQuade, Mike Wey) on an interim basis. Carlos Pereira (Cisco Fellow/Chief Architect) also reports to Liz Centoni and provides architectural oversight that intersects Bhaskar's engineering mandate. [See cx-org-structure.md -> leadership chain, key-people-directory.md -> Bhaskar Jayakrishnan, Liz Centoni, cx-pm-and-product-strategy.md]

Cross-domain connections -- Greg Leider Greg Leider is the CXPM SaC product management lead. He connects the SaC engineering thread (Thomas Dominic, Chandini Goli, Richard Froom on the CXE side) to the offer definition and go-to-market thread in CXPM. Greg's role is the CXPM counterpart to the CXE SaC tooling team, and his product decisions shape the CAF, NaC API, and SaC AI Assistant feature roadmaps. [See cx-pm-and-product-strategy.md -> CXPM SaC leads, service-portfolio.md -> SaC offer, key-people-directory.md -> Greg Leider]

Cross-domain connections -- Wes Moss Wes Moss is named as the US delivery example for test and validation execution, representing the theater delivery layer that consumes AVF and CXTM outputs. He connects the T&V engineering thread (Rosilina Varughese, Richard Froom, AVF on Cisco IQ) to field delivery execution, and links to the CXPM T&V PM layer (Radha Shastri, Patrick Pless, Mac Carr). [See cx-org-structure.md -> CX Theaters, service-portfolio.md -> SVS delivery model, key-people-directory.md -> Wes Moss]

The platform-to-offer map
Offer or motion	Vehicle	CXE platform or tool	Delivery consumption model	Customer outcome
Solution Validation Services (SVS)	Cisco Professional Services Transactional (formerly AS-T / PS-T)	CXTM, transitioning to AVF on Cisco IQ	Delivery engineers run lab-based validation workflows	Lower deployment risk, faster adoption
Continuous Automation and Integration Testing (CAIT)	Cisco Professional Services Subscription (formerly LCS)	Assessment and AVF-aligned capabilities on Cisco IQ	Recurring delivery and validation motion	Ongoing assurance for AI infrastructure
Services as Code (SaC)	Cisco Professional Services Subscription (formerly LCS)	Common Automation Framework (CAF), SaC AI Assistant, Network as Code Application Programming Interface (NaC API)	Engineers use code-driven automation in customer environments	Faster, repeatable, lower-risk delivery
Automated Fault Management (AFM)	Cisco Professional Services Subscription (formerly LCS)	AFM app and operational workflows	Support and service teams act on proactive alerts	Faster detection and remediation
Support case transformation	Support Services	Cisco AI Assistant for Support, TAC AI, Cisco IQ troubleshooting	Support engineers and customers interact through assisted workflows	Faster resolution and higher CSAT
Renewals and adoption	Recurring revenue motions	CX Assistant for Renewals and Adoption	Sellers and adoption teams use assistant outputs	Better research speed, renewal insight, adoption planning

Cross-domain connections -- Cisco Professional Services Subscription (formerly Lifecycle Services / LCS) The Cisco Professional Services Subscription vehicle (rebranded December 14, 2025 from Lifecycle Services / LCS) carries SaC, CAIT, and AFM. It is the recurring-revenue commercial wrapper for CXE's most strategically important PS delivery tooling. The vehicle thread connects CXPM offer definitions (Surbhi Kaul, Vikram Rao), CXE engineering builds (Richard Froom team for T&V and SaC, Shubha Pant team for AI), and CX Delivery execution. The LCS name appears in historical documents; Cisco Professional Services Subscription is the current canonical name. [See service-portfolio.md -> Cisco Professional Services Subscription, cx-pm-and-product-strategy.md -> vehicle strategy, glossary entries]

Cross-domain connections -- Cisco Professional Services Transactional (formerly AS-T / PS-T) The Cisco Professional Services Transactional vehicle (rebranded December 14, 2025 from AS-T/PS-T) carries SVS. It is the project-based commercial wrapper for transactional validation engagements. The vehicle thread connects the T&V engineering chain (CXTM, AVF, Rosilina Varughese, Richard Froom) to the CXPM offer definition layer (Radha Shastri, Patrick Pless, Mac Carr for T&V PM) and field delivery execution (Wes Moss). Historical names AS-T, PS-T, and Advanced Services Transactional map to this vehicle. [See service-portfolio.md -> Cisco Professional Services Transactional, glossary entries, key-people-directory.md -> Richard Froom]

Cross-domain connections -- Cisco IQ (platform) Cisco IQ is the central SaaS-plus-on-prem platform unifying CXE application outputs. It is the convergence destination for AVF, SaC AI Assistant, AFM, support AI, and renewals/adoption AI. The platform runs on foundations built by Ran Ilany's team (Data Fabric, IAM, common services, AI framework) and hosts applications built by Chris Dexter's and Richard Froom's teams. IQ SaaS and IQ Link GA beginning of Q4 FY26; IQ Virtual Appliance (air-gapped) GA Q1 FY27; IQ Virtual Appliance (tethered) GA Q2 FY27. Cisco IQ appears in nearly every cross-file thread in this knowledge base. [See cisco-iq-platform.md, cx-org-structure.md -> CXE teams, service-portfolio.md -> offer delivery paths]

The architecture-to-business map
Architecture investment	Business reason
Identity and entitlements	Required for partner, customer, and engineer persona support
Data Fabric	Required for cross-app intelligence and reusable data access
Common services	Required to avoid rebuilding the same capabilities in every app
AI framework	Required to scale assistants and agents safely
Connector and IQ Link (formerly cloud assist)	Required to support hybrid and on-premises customers
On-premises release management	Required for regulated and air-gapped service motions
Unified testing and observability	Required to keep a multi-app platform reliable
Historical-to-current term mapping for CXE conversations
Historical term	Current interpretation
AS-T	Same as PS-T; current name is Cisco Professional Services Transactional
BCS	Retired; replaced by Lifecycle Services (LCS), now Cisco Professional Services Subscription
SNTC portal	Legacy support portal being decommissioned or migrated away from in current platform motions
Legacy validation tooling	Source assets and workflows for AVF convergence
SAS	Former name for Cisco Professional Services Attached (renamed December 14, 2025)
Standard Support	Renamed to Basic Support effective April 27, 2026
Enhanced Support	Renamed to Standard Support effective April 27, 2026
Why the internalized handoff matters

Because both CXPM and CX Engineering sit inside Bhaskar Jayakrishnan's span, the handoff between offer definition and platform build is partially internalized rather than fully cross-organizational. That compressed distance is a major reason Cisco IQ and adjacent tooling can be treated as strategic CX assets rather than isolated engineering projects. It also means prioritization, tradeoff decisions, and alignment between what is sold, what is delivered, and what is technically possible can move faster than in organizations where those functions are structurally separated.

Cross-domain connections -- CXPM-CXE operating model The CXPM-CXE model is the structural mechanism that links offer intent to engineering delivery. CXPM defines offers (Surbhi Kaul, Vikram Rao, Evan Parthenis, Dan McQuade, Mike Wey for offer and vehicle management; Greg Leider for SaC; Radha Shastri/Patrick Pless/Mac Carr for T&V). CXE builds and maintains the platforms and tools. CX Delivery consumes them in field and centralized execution. Bhaskar Jayakrishnan's interim CXPM role makes this chain unusually tight at the top. The model appears in cx-pm-and-product-strategy.md (offer side) and cx-org-structure.md (org side). [See cx-pm-and-product-strategy.md -> CXPM-CXE operating model, cx-org-structure.md -> leadership chain]

What a new CXE engineer should infer
If the work is customer or delivery facing and repeatable, CXE may be trying to platformize it.
If a service capability exists in isolation today, Cisco IQ is the likely convergence destination.
If an AI feature is being built, evaluation and governance will matter as much as the model itself.
If a workflow must work in a regulated customer environment, on-premises and air-gapped deployment patterns are not optional.
What a new CX leader should infer
CXE is one of the main execution engines behind Cisco's CX transformation story.
It is where service offers become scalable software-enabled motions.
It is where support modernization and professional services modernization increasingly meet.
It is where shared platform economics can either unlock or constrain the future service portfolio.
Over time, the same engineered capabilities can move from professional services into Cisco Support, which is why CX Engineering sits at the center of CX transformation rather than at the edge of it.
Shared platform and data teams create the common runtime used across CX applications; AI and architecture teams ensure those applications are governed, reusable, and scalable; and professional-services-oriented automation work links engineering output directly to delivery use cases such as validation, remediation, and lifecycle management.

Cross-domain connections -- Carlos Pereira Carlos Pereira is a Cisco Fellow and Chief Architect who reports to Liz Centoni (not to Bhaskar). He provides cross-cutting architectural guidance that intersects CXE platform investments and Cisco IQ design decisions. His role is not inside CXE's reporting chain but is relevant context for senior leaders: architectural governance at the CX level flows through Carlos, and his views on platform design and standards can shape what CXE builds and how it is structured. [See cx-org-structure.md -> Cisco Fellow/Chief Architect, key-people-directory.md -> Carlos Pereira, Liz Centoni]

Key connection threads to keep explicit
Offer to vehicle: every offer covered in this file maps to either Cisco Professional Services Subscription (recurring) or Cisco Professional Services Transactional (project-based).
Offer to delivery organization: CX Delivery (theaters and centers) is the execution arm consuming CXE tooling.
Offer to engineering tool or application: every major offer has a named CXE tool or Cisco IQ app.
Engineering tool to Cisco IQ runtime or platform foundation: the convergence destination for most CXE delivery tooling is Cisco IQ.
AI capability to quality and governance mechanism: AI work under Shubha Pant is paired with evaluation services and trust controls.
Historical tool to future platform path: CXTM is the historical baseline; AVF on Cisco IQ is the forward path. CAF/SaC AI Assistant extends the SaC toolchain. LCS/AS-T are the legacy commercial names.
Important open items and explicit unknowns
Topic	Current status
Exact published owner of the SharePoint Professional Services Infrastructure page	[UNKNOWN]
Full public expansion of every legacy validation acronym consolidated into AVF	[UNKNOWN]
Exact final scope boundary between AVF and adjacent assessment apps	[TBD]
Full detailed remit of Dalvis Desselle in this source set	[UNKNOWN]
Full detailed remit of Sebastien Rosset in this source set	[UNKNOWN]
Exact current PM owner for AFM in this source set	[UNKNOWN]
Executive takeaways
CX Engineering is the software backbone of Cisco CX service transformation.
Bhaskar Jayakrishnan's organization spans platform, applications, artificial intelligence, operations, and product management because the mission requires all of them working as one system.
Cisco IQ is the center of that system.
CXTM, AVF, SaC tooling, and AFM show how CXE supports both new growth motions and legacy operational commitments.
The most important lens is not any single app.
The most important lens is the chain from offer definition to engineering build to delivery execution to customer outcome.
In that chain, CXE is the layer that turns service knowledge into repeatable digital advantage.
Additional reference notes for onboarding continuity
For deeper platform details, see [cisco-iq-platform.md] when available.
For broader product and offer definition context, see [cx-pm-and-product-strategy.md] when available.
For commercial vehicle and offer family context, see [service-portfolio.md] when available.
For named individuals across the broader organization, see [key-people-directory.md] when available.
Extended onboarding appendix: capability by leader
Leader	Capability areas repeatedly associated with the leader
Bhaskar Jayakrishnan	CXE mission, Cisco IQ strategy, AI-led platforms, interim CXPM oversight
Chris Dexter	Cisco IQ apps, support ecosystem, data foundation, connector, assets, support AI
Ran Ilany	Platform infrastructure, identity, Data Fabric, common services, AI framework
Richard Froom	CXTM, AVF, on-premises lifecycle, CAF, NaC API, Data Fabric on-premises
Ram Jayaram	Renewals assistant, adoption assistant, seller workflows
Ullie Versavel	In-product support, guided workflows, digital adoption, Webex Contact Center transitions
Koree Mires	Support assistant, TAC engineer assistant, sentiment, ServiceNow workflows
Manish Jain	App runtime, LLM proxy, scheduler, script manager, workflow engine, migration automation
Sastry Kuchimanchi	Delivery intelligence, documentation automation, SLAM, learning app, PS delivery assistant
Shubha Pant	AI incubation, evaluation services, customer intent extraction, intelligence on edge
Smita Nambiar	Resource governance, Jira standards, charters, execution visibility
Extended onboarding appendix: capability by service motion
Service motion	CXE role
Plan	Assessments, intent extraction, demand and skills intelligence
Design	Validation planning, software recommendations, migration discovery
Implement	Script execution, Services as Code, guided workflows, documentation automation
Operate	Support assistants, fault management, CMS workflow automation
Optimize	Performance insights, recommendations, adoption and renewal intelligence
Support	Case management, troubleshooting agents, sentiment and deflection flows
Extended onboarding appendix: what is reusable versus offer-specific
Type	Examples
Reusable platform capability	IAM, Data Fabric, common services, AI framework, Polarity UI, SRE
Reusable service tooling	CXTM test assets, SLIC execution, CAF framework, NaC API
Offer-aligned application	AVF for validation, SaC assistant flows, AFM operations, renewals assistant
Delivery-specific execution	Customer lab setup, project configuration, field workflow tailoring
Final synthesis
The right way to orient to CX Engineering is to start with the business model, then map platforms, then map applications, then map delivery execution.
Once that chain is visible, the organization structure makes sense.
Once the organization structure makes sense, the individual platforms and tools fit into place.
This file is one node in a cross-file knowledge graph; the most important relationships extend outward to cisco-iq-platform.md, cx-pm-and-product-strategy.md, service-portfolio.md, cx-org-structure.md, and key-people-directory.md.