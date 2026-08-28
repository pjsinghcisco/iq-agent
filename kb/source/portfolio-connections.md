How This Connects

This file is the portfolio view of a broader CX operating model. On its own, the service catalog can look like branding and packaging. In practice, it is the link between commercial strategy, delivery execution, and engineering investment.

Offer to vehicle

This file establishes which named services are offers and which labels are commercial vehicles:

Cisco Professional Services Subscription (formerly Lifecycle Services / LCS), Cisco Professional Services Attached (formerly Solution Attached Services / SAS), and Cisco Professional Services Transactional (formerly Advanced Services Transactional / AS-T, Professional Services Transactional / PS-T) are packaging vehicles
offers such as Service as Code (SaC), Continuous Automation and Integration Testing (CAIT), Automated Fault Management (AFM), and Solution Validation Service (SVS) flow through those vehicles

That distinction is the foundation for interpreting roadmap and execution artifacts across CX. Support offers are framed through support tiers and sold through Enterprise Agreement (EA) and Annuity License Consumption (ALC) style motions. This explains why two offers in the same technical domain can transact very differently. CAIT and SVS are the clearest paired example: both are Test and Validation offers, but CAIT is subscription through Cisco Professional Services Subscription and SVS is project-based through Cisco Professional Services Transactional.

Vehicle to buying program

The commercial vehicles explain service packaging. EA and ALC explain how the offer is bought. A single offer can therefore carry both a vehicle story and a buying-program story. EA and ALC are buying programs, not vehicles; that distinction matters when modeling revenue and renewal accountability.

Offer to delivery organization

The service portfolio maps to delivery-accountability patterns:

theaters (CX Americas, CX EMEA, CX APJC) are primarily aligned to Professional Services delivery
CX Centers (globally, under Buffy Ransom) are primarily aligned to Support Services, while also contributing to shared Professional Services delivery

A service is only as scalable as its delivery model. The portfolio must be designed for both paths. The delivery model follows the offer family more than the technical domain alone. The canonical SVS and CAIT model explicitly spans CX Centers and theater delivery participation, demonstrating that shared specialist execution crosses both.

Cross-domain connections: CX Americas (org) Delivers: PS offers (SaC, SVS, C&R, AFM) across Americas segments (GES / USPS / SP / LATAM / Canada). Leader: Eric Knipp. Sub-leaders: Jesse Reed (USPS), James Israel (SP), Tal Schierau (Canada+Acceleration), Brad Myers (Splunk PS). CXPM partner: Surbhi Kaul. [See cx-org-structure.md -> CX Americas section]

Cross-domain connections: CX EMEA (org) Delivers: PS transformation offers across EMEA. Leader: Adele Trombetta. Sub-leaders: James Reid (Acceleration), Michael Kaemper (CTO), Pablo Gabriel Steiner (SP), Sayed Hashish (MEA). CXPM partner: Surbhi Kaul. [See cx-org-structure.md -> CX EMEA section]

Cross-domain connections: CX APJC (org) Delivers: AI and infrastructure transformation PS offers across APJC. Leader: Jacqueline Guichelaar. Sub-leaders: Dharmesh Malhotra (SP), Flora Fang (Greater China), Hiroki Yoshida (APJ SP Transformation), Keisuke Mochizuki (Japan). CXPM partner: Surbhi Kaul. [See cx-org-structure.md -> CX APJC section]

Offer to CX Product Management and CX Engineering

The verified operating split is explicit:

Customer Experience Product Management (CXPM) defines the offer, requirements, and value proposition
Customer Experience Engineering (CX Engineering) builds the tools, platforms, and applications that support the offer

The portfolio does not stop at naming. Each commercial motion has an engineering consequence. SaC requires automation tooling such as Common Automation Framework (CAF), Network as Code Application Programming Interface (NaC API), and SaC AI Assistant. Test and Validation offers require the CX Test Automation Manager (CXTM) to Automated Validation Framework (AVF) path. Digitized-delivery and automation offers require common services, workflow, scheduling, and application runtime support.

The interim coupling of CXPM and CX Engineering leadership under Bhaskar Jayakrishnan is strategically meaningful. It reflects how intertwined the service portfolio and engineering platform have become. Offer simplification without platform support creates confusion; platform support without clear offer design creates tool sprawl.

Cross-domain connections: Surbhi Kaul Connects to: SaC (Greg Leider), SVS and CAIT (T&V PMs) via Cisco PS Subscription and Cisco PS Transactional to theater PS teams and CX Centers. CXE counterpart: Richard Froom (SaC tooling and AVF). Manages: Milton Hilliard (Director CXPM; Greg Leider for SaC and Patrick Pless for T&V report to Milton). Reports to: Bhaskar Jayakrishnan (interim CXPM leader / SVP CXE). [See cx-pm-and-product-strategy.md -> Surbhi Kaul section]

Cross-domain connections: Milton Hilliard Connects to: SaC offer (via Greg Leider) via CAF/NaC API/SaC AI Assistant to Cisco PS Subscription. Also anchors T&V thread (via Patrick Pless, who manages Mac Carr and Radha Shastri) via SVS (PS Transactional) + CAIT (PS Subscription). Q4 FY26 post-GA narrative lead for Cisco IQ. Reports to: Surbhi Kaul (VP CXPM Offer and Services PM). [See cx-pm-and-product-strategy.md -> Milton Hilliard section]

CX Engineering to Cisco IQ

Professional Services execution materials make clear that the portfolio increasingly depends on Cisco IQ as the runtime environment for delivery applications. The portfolio connects to:

Automated Validation Framework (AVF) running as a Cisco IQ application
CX Test Automation Manager (CXTM) migration or feature consolidation toward AVF on Cisco IQ
SaC AI Assistant and related automation tools with Cisco IQ integration
common services such as scheduling, application runtime, and Large Language Model (LLM) proxy integration
on-premises and software-as-a-service deployment paths for field and customer use cases

Cisco IQ began primarily as the support platform story. It is increasingly also the runtime surface for selected Professional Services applications. The portfolio is therefore not just sold through Cisco commercial systems. It is increasingly delivered through a common CX platform stack.

Offer area	Delivery and tooling example	Platform implication
Test and Validation	CXTM to AVF migration	Validation workflows move toward Cisco IQ-hosted experience
SaC	SaC AI Assistant, CAF, NaC API	Automation tooling increasingly exposed through or integrated with Cisco IQ
Support Services	Assets, Assessments, Troubleshooting, and AI Assistant apps on Cisco IQ	Support Services delivery experience consolidated on the Cisco IQ platform across Basic, Standard, and Signature tiers
Cross-offer platform services	Shared common services, data fabric, and user experience layers	Reduces bespoke tooling per offer and improves reuse across portfolio areas
Support pull-through and portfolio economics

Test and Validation capabilities on AVF are positioned not only as delivery-efficiency tools but also as:

a Cisco Support Signature upsell driver
a Professional Services pull-through engine
a margin-improvement lever through delivery efficiency

Premium support insights can create Professional Services demand. Signature support capabilities are positioned as upsell drivers. This demonstrates that service portfolio design, delivery tooling, and platform architecture are part of one business system. Support and Professional Services should not be run as disconnected businesses.

Historical names to current operating model

Knowing the rename chain is required to interpret historical reporting and current-state plans. Without that translation layer, leadership can easily misunderstand both reporting history and current-state plans:

SNTC, SWSS, SSPT, and Success Tracks map into the current Cisco Support understanding
Business Critical Services (BCS) is historical context only; Lifecycle Services (LCS) replaced it fully
LCS maps to Cisco Professional Services Subscription as the prior label
AS-T and PS-T map to Cisco Professional Services Transactional as prior labels
Expect historical names to persist in field language long after portfolio simplification is announced
Executive takeaways
Treat the service portfolio as a system, not a menu.
Distinguish the offer from the vehicle.
Distinguish the offer family from the buying program.
Distinguish the delivery organization from the engineering toolchain.
Distinguish the commercial rename from the actual operating change.
Expect Cisco IQ to matter more over time, not less.
Expect premium support and Professional Services to become more interconnected.
Questions a senior leader should now be able to answer
Why is LCS still referenced in some materials when the current name is Cisco Professional Services Subscription?
Why is SVS a Cisco Professional Services Transactional motion while CAIT is a Cisco Professional Services Subscription motion?
Why does Cisco IQ matter to Support Services and also to selected Professional Services?
Why do theaters and centers both show up in some validation offer delivery models?
Why do AVF, SaC, Connector, IAM, and Data Fabric matter to revenue, not just to engineering?
Why can support simplification create Professional Services growth?
Final synthesis
Cisco Support is the simplified face of the support portfolio.
Cisco Professional Services Subscription and Cisco Professional Services Transactional are the key Professional Services packaging constructs.
EA and ALC are the major buying programs through which those offers become transactable.
CXPM defines what the service is.
CX Engineering defines how it becomes scalable.
CX Delivery (theaters and CX Centers) defines how it reaches the customer.
Cisco IQ is becoming the platform where more of that system comes together.

A vehicle like Cisco Professional Services Transactional does not deliver value by itself. Value is created when the right delivery organization uses the right toolchain on the right platform to execute the offer that CXPM defined.

Example questions answered by this file
Which current offers sit inside Support Services and Professional Services?
Which historical names still appear in roadmaps, contracts, and field language?
Which offers are carried through Cisco Professional Services Subscription (formerly LCS) versus Cisco Professional Services Transactional (formerly PS-T)?
How do EA and ALC influence buying motions?
Which offerings are delivered primarily by theaters versus centers?
Which offerings depend on Cisco IQ, AVF, CAF, NaC API, AI Assistant, Connector, Data Fabric, or IAM?
How does an offer such as SVS connect to CXPM, CX Engineering, and the delivery organization?
Why is the December 14, 2025 rebrand a naming event rather than a delivery model reset?
What is the difference between a vehicle and an offer in the Cisco Professional Services portfolio?
Cross-file navigation

For the full operating model, read this file together with:

cx-org-structure.md for theater and CX Centers accountability
cx-pm-and-product-strategy.md for how CXPM defines and prioritizes offers
cx-engineering.md for the org that builds delivery tooling and applications
cisco-iq-platform.md for the runtime platform that hosts validation, automation, and delivery capabilities

The canonical end-to-end chain should always stay traceable:

Customer engagement offer -> commercial vehicle -> delivery organization -> CXPM requirements -> CX Engineering tooling -> Cisco IQ runtime -> customer outcome

That is the core reason this portfolio file exists.

A new CX executive who can trace a named service through offer, vehicle, delivery org, CXPM requirements owner, CX Engineering toolchain, and Cisco IQ runtime is ready to contribute to portfolio strategy, delivery planning, and engineering investment decisions across CX.