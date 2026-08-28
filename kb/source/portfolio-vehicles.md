Commercial Vehicles and Offer Packaging

The most important commercial concept in the Cisco Professional Services portfolio is the distinction between a vehicle and an offer.

A commercial vehicle is the packaging model through which Cisco sells a service. It determines how the engagement is transacted, quoted, renewed, and scoped.
An offer is the customer-facing capability or engagement the customer actually buys and consumes.

User-verified facts explicitly state that Cisco Professional Services Subscription (formerly Lifecycle Services (LCS)) and Cisco Professional Services Transactional (formerly Advanced Services Transactional (AS-T) / Professional Services Transactional (PS-T)) are vehicles, not customer outcomes. The actual customer-facing Professional Services offers are numerous and are transacted through those vehicles. Many internal artifacts use older vehicle names such as LCS or PS-T in ways that can be mistaken for offer names. That conflation is the primary reading error in this domain.

Transaction vehicles matter because they shape quote behavior, duration, renewal logic, delivery expectations, and tooling assumptions. They also influence how Customer Experience Product Management (CXPM) frames the offer and how delivery organizations plan capacity.

Current Professional Services vehicles
Current vehicle	Former name(s)	Commercial pattern	Typical use
Cisco Professional Services Subscription	Lifecycle Services (LCS)	Ongoing subscription	Recurring consultative lifecycle work aligned to customer-specified business outcomes
Cisco Professional Services Attached	Solution Attached Services (SAS)	Attached to product purchase	Consulting activities aligned to a specific Cisco product or product family, covering onboarding, implementation, adoption, and optimization
Cisco Professional Services Transactional	Advanced Services Transactional (AS-T), Professional Services Transactional (PS-T)	Time-bound, one-time or scoped engagement	Project-based or statement-of-work-led services purchased separately from the subscription vehicle

The critical point is that these are packaging and transaction vehicles, not the offers themselves. A customer does not buy "LCS" or "PS-T" as the outcome. Instead, the customer buys an offer, capability, or scoped engagement that is commercially packaged through one of these vehicles.

This structure clarifies why the December 2025 rebrand mattered. Cisco did not remove Professional Services offers. It simplified the packaging layer so customers and sellers could understand them under one common brand. The underlying commercial mechanics -- what customers pay, how they renew, and how services are delivered -- did not change.

Service-type layer inside the subscription model

Within Cisco Professional Services Subscription (formerly LCS), Cisco's current service description identifies three service types:

Service type	Core purpose	How Cisco describes it
Outcome Services	Outcome-led consulting	Align to customer-specified business outcomes
Expert-as-a-Service	Domain expertise on demand	Align to a technology, architecture, or solution
Attached Services	Product-focused consulting	Align to a Cisco product or family of products

These service types sit inside the subscription commercial construct. They are separate from the delivery components described in the next subsection.

Core delivery components inside the subscription model

Cisco organizes the practical delivery of Cisco Professional Services Subscription into the following core and add-on components:

Component or add-on	What it does	Evidence-backed examples
Outcome Consulting (core)	Consulting aligned to customer-specified business outcomes	Identifying priorities, baseline measurement, recommendations, implementation assistance, ongoing snapshots
Digital Insights (core)	Tools-based analysis supporting outcome consulting	Configuration analysis, lifecycle milestone tracking, software version recommendations, risk-of-service-impact analysis
Project Management (core)	Scheduling, delivery planning, and quarterly reporting	90-day delivery plans, quarterly activity and artifact reports
Scrum Services (add-on)	Additional consultative capabilities across business outcome areas	Planning and architecture, design engineering, test planning, test execution, SaC, observability, cloud transformation
Expert-as-a-Service (add-on)	Consulting aligned to a specific technology, architecture, or solution	Consulting engineer and solution architect guidance

The subscription model is explicitly consultative rather than hourly labor resale. Cisco states that it is not a time-and-materials construct, that it supplements an existing support agreement, and that it is tied to supported Cisco technologies. Core subscription delivery elements include outcome consulting, digital insights, project management, and expanded consultative activities through scrum services. A smaller-scale Outcome Scale option is also available for more incremental engagements.

The subscription service description explicitly excludes Cisco Professional Services Transactional work. Subject-matter-expert or statement-of-work-based transactional services are not covered by the subscription document and must be purchased separately. That distinction aligns with the user-verified portfolio framing: recurring consultative motions belong under the subscription vehicle, while time-bound scoped engagements belong under the transactional vehicle.

Business outcomes orientation of Cisco Professional Services Subscription

The subscription vehicle is aligned to customer-defined business outcomes rather than discrete tasks or project deliverables. The full set of outcome categories that the subscription vehicle has historically been tied to is:

#	Business outcome
1	Reduce Risk
2	Reduce Cost
3	Enhance Security
4	Demonstrate Compliance
5	Optimize Productivity
6	Manage Reputation and Improve Brand
7	Enable Business Capabilities Through New Technology
8	Digital Transformation
9	Grow Revenues
10	Improve End User Experience
11	Improve Customer Experience

This orientation explains why the subscription vehicle can carry multiple offers over time. The engagement structure allows Cisco to align ongoing consulting activities to evolving customer priorities rather than a single fixed scope.

Support baseline and prerequisites

Cisco Professional Services Subscription requires an active Cisco support baseline rather than acting as a standalone substitute for support. The current service description simplifies the prerequisite to Cisco Support Services or Cisco Partner Support. Historical versions of the requirement included named legacy support brands such as Smart Net Total Care (SNTC), Software Support Services (SWSS), Solution Support, Limited Lifetime Warranty, Software Application Services, and Partner Support Service. Those historical names map to the current Cisco Support family.

In practice, this means packaging is layered:

A support relationship establishes entitlement and support coverage.
A Professional Services vehicle packages the consulting or lifecycle engagement.
The specific offer defines what the customer receives.

That is why the portfolio should not be read as support versus Professional Services in a zero-sum sense. Support often underpins the commercial context in which Professional Services subscription is sold.

Offer examples by vehicle
Offer	Offer type	Vehicle	Why it fits
Service as Code (SaC)	Automation and delivery model offer	Cisco Professional Services Subscription	Ongoing lifecycle and automation-oriented consulting model
Continuous Automation and Integration Testing (CAIT)	Test and Validation offer	Cisco Professional Services Subscription	Subscription Test and Validation example; recurring engagement aligned to outcome delivery
Automated Fault Management (AFM)	Professional Services offer	Cisco Professional Services Subscription	Subscription offer example in user-verified portfolio map; lifecycle operations and automation context
Solution Validation Services (SVS)	Test and Validation offer	Cisco Professional Services Transactional	Project-based, time-bound engagement; validated by service overview evidence

These examples are illustrative, not exhaustive. The corpus does not provide a complete offer catalog for every vehicle. This file uses only examples directly supported by verified facts and raw sources.

This structure also explains why engineering platform work often spans multiple offers. The Professional Services commit material positions Automated Validation Framework (AVF) on Cisco IQ as a next-generation validation platform across SVS, CAIT, and Compliance and Remediation (C&R) rather than as a one-off tool for a single service. The offer may vary, and the commercial vehicle may vary, but the enabling delivery tooling can be shared across the portfolio.

Cross-domain connections: SaC Commercial vehicle: Cisco PS Subscription (formerly LCS; renamed Dec 14 2025). CXPM owner: Greg Leider (under Milton Hilliard). CXE tools: CAF, NaC API, SaC AI Assistant (built by Thomas Dominic and Chandini Goli under Richard Froom). Delivery org: theater PS teams (Eric Knipp / Adele Trombetta / Jacqueline Guichelaar). Cisco IQ surface: SaC AI Assistant on-prem deployment. [See cx-engineering.md -> SaC toolchain section; cx-pm-and-product-strategy.md -> Greg Leider section]

Cross-domain connections: CAIT Commercial vehicle: Cisco PS Subscription (formerly LCS; renamed Dec 14 2025). CXPM owner: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. CXE tools: AVF (on Cisco IQ; replacing CXTM), engineering by Rosilina Varughese under Richard Froom. Delivery org: Wes Moss (CX Centers Americas) and theater PS teams. Cisco IQ surface: AVF app. [See cx-engineering.md -> AVF section; cx-pm-and-product-strategy.md -> T&V PMs section]

Cross-domain connections: SVS Commercial vehicle: Cisco PS Transactional (formerly AS-T / PS-T; renamed Dec 14 2025). CXPM owner: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. CXE tools: AVF (on Cisco IQ), Spirent. Delivery org: Wes Moss (CX Centers Americas) and theater PS teams (Eric Knipp). Cisco IQ surface: AVF app. [See cx-engineering.md -> AVF/SVS section; cx-org-structure.md -> Wes Moss section]

Cross-domain connections: AFM Commercial vehicle: Cisco PS Subscription (formerly LCS; renamed Dec 14 2025). CXPM owner: [TBD -- limited documentation in available sources]. CXE tool: AFM (syslog-based proactive fault detection; RTB/sustenance mode). Delivery org: [TBD -- theater PS teams]. Note: AFM is in run-the-business/sustenance mode; limited new investment. [See cx-engineering.md -> AFM section]

Delivery and engineering implications by vehicle

Cisco Professional Services Subscription delivery implications:

The subscription vehicle is primarily a professional services delivery motion, making CX theaters highly relevant since they focus primarily on Professional Services execution.
CX Centers can still participate where shared delivery or specialized engineering-backed execution is required.
Delivery is therefore cross-organizational even when the commercial vehicle is a single subscription construct.
The subscription vehicle works best when digital insights and delivery tooling are reusable. That is why CX Engineering investment in Cisco IQ, automation frameworks, document automation, and professional services tooling matters.

Cisco Professional Services Transactional delivery implications:

CX theaters are the primary delivery pattern for transactional engagements.
CX Centers may still contribute specialized execution capacity, especially for test and validation work.
Transactional deals often expose the direct economic value of CX Engineering tooling: faster validation, better automation, better documentation, better repeatability, and better project margin.
That is why AVF, migration automation, method-of-procedure (MOP) automation, and digitized delivery are strategically important to the transactional vehicle.

Cross-domain connections: AVF (Automated Validation Framework) Built by: Rosilina Varughese under Richard Froom (CX Engineering). Product direction owned by: Patrick Pless (T&V lead, under Milton Hilliard); Mac Carr and Radha Shastri report to Patrick. Enables: SVS and CAIT (and C&R). Transacted via: Cisco PS Transactional (SVS) and Cisco PS Subscription (CAIT). Delivered by: Wes Moss org (CX Centers / Americas). Runs on: Cisco IQ (Data Fabric integration, Polarity UI target; GA Q4 FY26). Predecessor: CXTM (transitioning to AVF). [See cx-engineering.md -> AVF section; cisco-iq-platform.md -> AVF runtime section]

Cisco Professional Services Attached

Cisco Professional Services Attached (formerly Solution Attached Services (SAS)) connects Professional Services directly to Cisco product sales motions. It is the vehicle for consulting activities aligned to a specific Cisco product or product family, covering onboarding, implementation, adoption, and optimization.

A naming overlap exists within the subscription service description, which also uses "Attached Services" as a service-type label. The consistent interpretation is that attached work remains part of the broader Professional Services family, but can be discussed either as a commercial vehicle (Cisco Professional Services Attached) or as a product-linked consulting pattern depending on context.

Buying programs are not vehicles

Enterprise Agreement (EA) and A La Carte (ALC) are buying and bundling routes, not standalone service families and not PS vehicles. They determine how offers are packaged, co-termed, and transacted at account level. An offer that fits EA can move differently in the market than an identical offer that only fits ALC. Professional Services subscription motions can be easier to scale when co-termed in EA, and roadmap materials explicitly reference PS subscription ordering in EA context. However, for portfolio literacy purposes, EA and ALC should be held conceptually separate from the three PS vehicles.

Cross-domain connections: Enterprise Agreement (EA) Buying program. Bundles: Cisco Support tiers and PS vehicles (Subscription/Attached/Transactional). CXPM owner: Dan McQuade (Partner Offers and Pricing Strategy). Transacted via: CCW and CCW-R. [See cx-pm-and-product-strategy.md -> Dan McQuade section]

Packaging and operating model implications

Commercial packaging decisions shape downstream execution:

they determine whether the engagement is ongoing or time-bound
they influence which delivery teams are involved
they affect which CX Engineering tools and Cisco IQ applications are prioritized
they shape margin, upsell, and pull-through narratives in Professional Services planning

The vehicle is commercial packaging, but it is also a signal to the rest of CX about how delivery and engineering should prepare to support the offer. An executive reading a vehicle name should read it as: what is the commercial form, who delivers it, and what engineering must be in place to support it.

Per-Vehicle Deep Dives

The following subsections provide the full narrative treatment for each transaction vehicle, drawing on v0.3 as the primary source. These complement the summary tables above.

Cisco Professional Services Subscription (formerly Lifecycle Services (LCS))

Cisco Professional Services Subscription is the current subscription vehicle for professional services, formerly named Lifecycle Services (LCS). It is consulting-oriented, aligned to customer-specified business outcomes, and ongoing rather than a one-time scoped project motion. It sits on top of a prerequisite support baseline.

What Cisco Professional Services Subscription is
A subscription professional services vehicle.
A way to package expert guidance, digital insights, project management, and consultative activities over time.
A vehicle that can carry multiple named offers.
A structure that allows Cisco to align services to business outcomes rather than a single fixed task.
What Cisco Professional Services Subscription is not
It is not the same thing as support.
It is not the same thing as Business Critical Services (BCS) (which is retired).
It is not merely a label for any recurring service.
It is not a one-time project vehicle.
Core service logic inside Cisco Professional Services Subscription
Outcome consulting.
Digital insights.
Project management.
Add-on consultative capabilities such as Scrum Services.
Expert-as-a-Service roles.
How Cisco Professional Services Subscription is delivered
Outcome Consulting aligns the engagement to customer priorities, baseline measures, and a plan of action.
Digital Insights provides configuration, lifecycle, security, and operational analysis to support the consulting motion.
Project Management structures the work, schedules meetings, and builds a 90-day delivery plan.
Quarterly reporting provides a recurring cadence on activities performed, upcoming work, and planned artifacts.
Cisco and the customer jointly identify projects and in-scope activities.
Customers are expected to submit requests to the Cisco project manager in writing using the agreed kickoff format.
Customers remain responsible for standards compliance, configuration changes, third-party relationships, and post-upgrade validation in maintenance windows.
Support baseline and prerequisites
Cisco Professional Services Subscription requires an active Cisco support baseline rather than acting as a standalone substitute for support.
Historical prerequisite examples in the LCS service description include Smart Net Total Care (SNTC), Software Support Services (SWSS), Solution Support, Limited Lifetime Warranty, Software Application Services, and Partner Support Service.
The current Cisco Professional Services Subscription description simplifies that prerequisite to Cisco Support Services or Cisco Partner Support, which is directionally consistent with the legacy LCS requirement.
Delivery implications
LCS engagements are professional services engagements. The theaters are highly relevant because they primarily focus on Professional Services delivery.
CX Centers can still participate where shared delivery or specialized engineering-backed execution is required.
Delivery is therefore cross-organizational even when the commercial vehicle is a single subscription construct.
Engineering implications
The subscription vehicle works best when digital insights and delivery tooling are reusable.
That is why CX Engineering investment in Cisco IQ, automation frameworks, document automation, and Professional Services tooling matters.
The subscription vehicle is not just a commercial container: it is increasingly a platform-enabled service model.
Strategic value
Supports recurring customer engagement.
Aligns Cisco expertise to long-horizon customer outcomes.
Creates a natural home for automation-backed consultative services.
Provides a subscription bridge between support entitlements and higher-value Professional Services guidance.
Important nuance on terminology
Some newer artifacts use Cisco Professional Services Subscription language without retaining the LCS prior label.
This work product treats that as the current name for the historical LCS subscription motion.
The commercial logic remains the same even though the brand name changed on December 14, 2025.
Leaders reviewing older delivery materials, roadmap artifacts, and engineering references should preserve the LCS mapping for correct interpretation.
Open interpretation points
Exact quoting and systems behavior for the subscription vehicle can vary by program and timeframe.
Some attached service constructs appear in roadmap materials outside the four-vehicle simplification used in this file. Those are called out where relevant as adjacent constructs, not replacements for the subscription vehicle.
Where roadmap items are marked GA, EFT, or high-confidence roadmap, leaders should interpret EA and ALC eligibility accordingly.

Cross-domain connections: Cisco Professional Services Subscription Current name: Cisco Professional Services Subscription (formerly Lifecycle Services / LCS; formerly Business Critical Services / BCS). Renamed: Dec 14 2025. Offers transacted: SaC, CAIT, AFM, Outcome Services, Expert-as-a-Service, Attached Services. CXPM owner: Surbhi Kaul (VP Offer and Services PM) via Greg Leider (SaC lead, under Milton Hilliard) and Patrick Pless (T&V lead, under Milton Hilliard). [See cx-pm-and-product-strategy.md -> Surbhi Kaul / Milton Hilliard sections]

Cisco Professional Services Transactional (formerly Advanced Services Transactional (AS-T) / Professional Services Transactional (PS-T))

Cisco Professional Services Transactional is the primary project-based professional services vehicle. It is the current name for the former AS-T and PS-T labels. It is used for scoped, time-bound, or statement-of-work style professional services engagements.

What Cisco Professional Services Transactional is
A one-time or bounded project vehicle.
A way to package Professional Services where the engagement has a defined scope and duration.
The commercial route for many implementation, validation, migration, or targeted consulting engagements.
What Cisco Professional Services Transactional is not
It is not support.
It is not the same thing as Cisco Professional Services Subscription (formerly LCS).
It is not a recurring subscription wrapper.
It is not a buying program such as EA.
Offer examples that map to Cisco Professional Services Transactional
Solution Validation Services (SVS).
Product-specific plan, design, implement engagements where roadmap materials explicitly call out PS-T.
Certain migration and specialized consulting motions.
AI and security-themed Professional Services examples called out in roadmap materials.
Why SVS is the canonical Cisco Professional Services Transactional example
SVS is explicitly identified as a project-based, time-bound service.
SVS validates a customer environment before production deployment.
SVS uses dedicated labs, tools, and validation frameworks.
SVS therefore illustrates the full chain from transactional commercial motion to engineering-backed execution.
Delivery implications
Theaters are the primary delivery pattern because they primarily focus on Professional Services.
CX Centers may still contribute specialized execution capacity, especially for test and validation work.
The canonical example specifically notes that SVS and CAIT delivery spans both CX Centers and CX Delivery.
Engineering implications
Transactional deals often expose the direct economic value of CX Engineering tooling.
Faster validation, better automation, better documentation, better repeatability, and better project margin are all measurable outcomes of tooling investment.
That is why AVF, migration automation, MOP automation, and digitized delivery are strategically important to the transactional vehicle.
Strategic value
Enables high-value discrete consulting engagements.
Supports upsell and pull-through from support tiers.
Converts specialized expertise into bookable project revenue.
Creates a natural bridge between premium support insights and Professional Services execution.
Rename interpretation
When older artifacts refer to AS-T or PS-T, read them as Cisco Professional Services Transactional.
The vehicle intent is the same. The field should mentally normalize both prior labels.

Cross-domain connections: Cisco Professional Services Transactional Current name: Cisco Professional Services Transactional (formerly Advanced Services Transactional / AS-T; also PS-T). Renamed: Dec 14 2025. Offers transacted: SVS, PDI. CXPM owner: Surbhi Kaul (VP Offer and Services PM) via Patrick Pless (T&V lead under Milton Hilliard; Mac Carr and Radha Shastri report to Patrick). [See cx-pm-and-product-strategy.md -> Surbhi Kaul / T&V PMs sections]

Enterprise Agreement (EA)

Enterprise Agreement (EA) is a buying and bundling route, not a standalone service family. It matters because it changes how offers are packaged, co-termed, and transacted at account level. It is especially important for recurring and portfolio-led motions.

What EA does in the portfolio
Bundles services into a broader agreement structure.
Simplifies contract management for large customers.
Enables co-terming and portfolio bundling.
Supports expansion of selected support and Professional Services offers into broader account agreements.
Why EA matters to service portfolio design
CXPM does not just define the offer. It also defines whether the offer can be sold efficiently at scale.
EA is a key part of that transactability logic.
An offer that fits EA can move differently in the market than an identical offer that only fits ALC.
Examples of EA relevance in the current source set
Cisco Support tier availability and simplification.
Cisco Support Signature expansion.
Partner Advanced Support expansion.
Combined services motions.
PS subscription ordering in EA and LCS with EA demand forecasting logic.
Support and Professional Services co-terming improvements.
EA and support
Support tiers need parity across ALC and EA motions.
Rename waves and entitlement logic must be reflected in EA as well as in ALC.
This is one reason tier simplification is strategically important beyond just the customer-facing naming.
EA and Professional Services
Professional Services subscription motions can be easier to scale when co-termed in EA.
Roadmap materials explicitly reference PS subscription ordering in EA and LCS with EA demand forecasting logic.
The buying program is becoming part of portfolio instrumentation, not just contract administration.
Executive interpretation of EA
EA is where portfolio simplification, entitlement design, and buying-program engineering meet.
It is not optional background detail. It influences growth motions and operational scale.
Open interpretation points for EA
Exact EA eligibility varies by offer and by release maturity.
Some items are GA. Some are EFT. Some are high-confidence roadmap items.
Where a row in a mapping table is not fully confirmed, this file marks it clearly as [TBD] or [UNKNOWN].
Leaders evaluating EA motions for specific offers should validate the eligibility status against the current program guidance, not historical precedent alone.
Services EA hardware support policy changes (effective July 26, 2026)

Cisco is evolving Services Enterprise Agreement (EA) offer policies to improve CX revenue efficiency and align with global standards. Two changes apply to all new and renewed contracts starting July 26, 2026:

True Up model: Services EA hardware support changes from a True Forward to a True Up model.
Deal threshold: A minimum of $1M TCV (Total Contract Value) is required for all Services EA hardware support deals.

Rollout timeline:

Apr 27, 2026: External notification posted on Cisco.com.
May-July 2026: Internal and partner enablement.
Jul 26, 2026: Policy changes go live.

Enablement resources will be available starting May 2026. Questions: ask-services-ea@cisco.com.

Cross-domain connections: Enterprise Agreement (EA) Buying program. Bundles: Cisco Support tiers and PS vehicles (Subscription/Attached/Transactional). CXPM owner: Dan McQuade (Partner Offers and Pricing Strategy). Transacted via: CCW and CCW-R. Hardware support policy change (eff. Jul 26 2026): True Forward to True Up model; $1M TCV minimum threshold for hardware support deals. [See cx-pm-and-product-strategy.md -> Dan McQuade section]

A La Carte (ALC)

A La Carte (ALC) is the direct, discrete transacting route for services outside a broader EA bundle. It is a crucial part of the current portfolio because many launches, renames, and entitlement transitions first show up in ALC logic.

What ALC does in the portfolio
Supports direct purchase of individual service offers or tiers.
Provides the baseline lane for many support and Professional Services launches.
Acts as the most visible transactability path during rename or packaging transitions.
Why ALC matters
Many support tier renames first become visible in ALC behavior.
Signature availability is often tracked at ALC and then expanded into EA.
It is also the clearest place to see whether a portfolio simplification has actually landed in commerce tools.
ALC and support
Cisco Support tiers are heavily visible in ALC motions.
Signature support availability is tracked through ALC milestones.
Rename waves and SKU display changes are operationally important in ALC.
ALC and Professional Services
Cisco Professional Services Transactional motions often show up first or most clearly in ALC-style direct transaction paths.
LCS and related transitions can also have ALC implications when moving to EA or simplifying quote behavior.
ALC as the field reality layer
If the portfolio strategy says something is simplified, ALC shows whether it is actually buyable.
This is why transactability work is such an important adjacent theme in the roadmap.
Executive interpretation of ALC
ALC is not a side issue. It is one of the clearest places to see whether portfolio design is operationally real.