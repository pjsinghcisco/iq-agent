Data Fabric
What Data Fabric is

Data Fabric is the platform's shared data management and data processing layer. It provides a comprehensive model for data ingestion, transformation, storage, governance, monitoring, and exposure to applications. The documentation defines it as a comprehensive approach to managing diverse data sources, processing workflows, operational tasks, and analytical requirements within the platform. It is one of the most strategically important Cisco IQ services because many customer-facing insights, asset views, assessments, and AI-assisted workflows depend on it.

Data Fabric -- Cross-domain connections: Built by: Ran Ilany org (CX Engineering Platform Infrastructure). Product direction owned by: Hanan Bercu (CXPM Cisco IQ Platform). Enables: AVF, SaC tooling, support apps, and all Cisco IQ applications. Components: UDM, BAQS, ETL templates/instances. On-prem: PostgreSQL+AGE, Airflow KubernetesExecutor. Runs on: Cisco IQ (SaaS + on-prem). [See cx-engineering.md -> Data Fabric engineering section; cx-pm-and-product-strategy.md -> Hanan Bercu section]

Why Data Fabric matters
It gives Cisco IQ a standard data model and delivery pattern.
It reduces app-by-app data engineering fragmentation.
It supports both operational application use cases and analytical use cases.
It creates a path from raw source systems to reusable application-facing APIs.
It is foundational rather than ancillary: it is the structured system through which Cisco IQ applications get governed, queryable, application-ready data.
Data Fabric key benefits
Unified approach to accessing data across diverse systems.
Faster integration of enterprise and customer data.
Better governance and privacy through embedded policies.
Shared model definitions through cataloged schemas.
Reusable ETL patterns and event-driven extensions.
Direct path to GraphQL consumption through BAQS.
Core Data Fabric architecture
Layer	Role	Key services or artifacts
Modeling layer	Defines shared semantics	UDM entities, types, relationships
Connector layer	Connects to sources and destinations	S3, PostgreSQL, Snowflake, Iceberg, file connectors
Processing layer	Executes transformations and loads	ETL templates, ETL instances, Spark, Airflow workflows
Storage layer	Persists data	Iceberg data lakehouse, PostgreSQL consumption clones, object storage
Consumption layer	Exposes data to apps	BAQS, Trino, GraphQL, REST resolvers
Governance and operations layer	Tracks metadata, dependencies, deletion, and monitoring	Data Explorer, catalog APIs, deletion plans, metrics, notifications
Data Fabric concept flow
Data enters through connectors.
ETL templates define how data should be read, transformed, and written.
ETL instances bind runtime parameters and schedules or events.
Output lands in tables, usually Iceberg-backed by default.
Optional consumption clones push data into PostgreSQL for low-latency consumption patterns. Data is not automatically synchronized from Iceberg into the consumption database; the platform team must define consumption clones and wire ETL destinations explicitly.
BAQS and Trino expose the data to applications.
Monitoring and notification patterns make pipeline state visible to operators and downstream systems.
Data Fabric component taxonomy
Component Type	Platform Term	Description
Data source connectors	Connector	Pulls data from source systems into Data Fabric
Transformation Logic / Processor	ETL Template / ETL Instance	Applies transformation rules to data. Representative patterns include file-processor, manifest-processor, chained-processor, and debounced-csv-processor
Destination	Sink / Dataset	Stores or exposes processed data for consumption
Data Fabric components inventory
Component	What it does
Unified Data Model (UDM)	Standardizes schema definitions across applications
Data Explorer	Catalog and authoritative source for data model components
Data connectors	Describe source or destination access methods
ETL templates	Define reusable processing logic
ETL instances	Bind templates to runtime schedules, parameters, or events
Tables	Persist schema-driven data structures in storage systems
Consumption clones	Create consumption-specific physical copies, especially PostgreSQL
Trino	Federated query engine across data stores
BAQS	GraphQL data access layer on top of Trino and REST
Deletion plans	Safe dependency-aware resource deletion workflow
Metrics and logs	Operational visibility for ETL and connector execution
Unified Data Model framework

Unified Data Model (UDM) is the schema foundation of Data Fabric. It standardizes entities, types, and relationships. It acts as a single source of truth for structured data definitions. It supports discoverability through Data Explorer. The UDM is the most important architectural idea in the Data Fabric layer because Cisco IQ needs multiple applications to operate over common entities without every team defining its own incompatible schema vocabulary.

UDM (Unified Data Model) -- Cross-domain connections: Canonical schema framework for Data Fabric entities/types/relationships. Connects to: cx-engineering data architecture, glossary. Enables: AVF data model, SaC tooling data access, support app asset views. All Cisco IQ applications interacting with Data Fabric reference UDM schemas. [See cx-engineering.md -> Data Fabric architecture section; glossary.md -> UDM entry]

UDM design goals
Goal	Description
Consistent definitions	Avoid scattered schema definitions across teams
Versioning and evolution	Support controlled change over time
Embedded validation	Enforce formats, constraints, and quality rules
Reuse and extension	Support shared types and entity inheritance
Discoverability	Make models searchable and referenceable
Lakehouse alignment	Enable downstream table generation from model definitions
UDM component types
UDM component	Description
Entity	Business or operational object such as customer, device, or contract
Type	Reusable schema fragment such as identifier or timestamp
Relationship	Join-like definition that expresses logical links between entities
Entity modeling details
Entities are JSON Schema documents.
They define fields, descriptions, constraints, metadata, and validation rules.
They may contain synonyms and information blocks.
They can declare classifications such as confidential data.
Type modeling details
Types are reusable schema fragments.
They promote consistency across entities.
Common examples include identifiers, timestamps, ratings, genre-like domain fragments, and nested reusable pieces.
Relationship modeling details
Relationships are not defined as JSON Schema in the same way entities are.
They define directional links between entities.
They are used to drive join-table generation and lineage visibility.
They matter because they convert the data model into something applications and query layers can traverse.
Entity extension pattern
Data Fabric supports entity extension through allOf and schema reference patterns.
This allows a base entity to be reused while local extensions add new properties.
That helps teams avoid duplicating common schemas.
Metadata and governance in UDM
Metadata concept	Why it matters
Description	Makes schemas human-readable and answerable
Synonyms	Helps discoverability across teams
Validation rules	Supports quality enforcement and warnings
Origin	Preserves lineage and source identity
Classification	Supports confidentiality and governance needs
Validation tooling
Data models can be validated before upload.
The validator checks reference resolution.
It checks conformance with meta-schemas.
It checks relationship correctness.
This is important because Data Fabric expects disciplined schemas rather than loosely documented data contracts.
Catalog exposure
Once deployed, data models become visible in the catalog.
Individual components receive stable reference URLs.
Those references are then used by tables, ETL, validation flows, and downstream consumers.
Table architecture
Tables are created after a data model is deployed.
They reference the model through a catalog URL.
They can represent entities or relationships.
Relationship tables become link tables.
Table configuration model
Table field	Purpose
metadata.name	Table name
metadata.version	Semantic version
metadata.description	Human-readable purpose
metadata.labels	Grouping and filtering
confidentialityLevel	Sensitivity and governance
dataModelCatalogRef	Reference to entity or relationship in catalog
dataModelCatalogRefType	Entity or Relationship
consumptionClones	Optional extra access patterns
Consumption clone concept
By default, tables live in the data lakehouse, typically Iceberg-backed.
If an application needs direct low-latency access or a specific physical layout, it can define consumption clones.
PostgreSQL is the explicitly documented clone target.
A team may define multiple clones optimized for different access or partitioning patterns.
Why consumption clones matter
Some applications need end-user or app-serving latency that is not ideal directly from a lakehouse pattern.
Some access control patterns depend on partitioning by tenant or account identifiers.
Some GraphQL or application access patterns need a relational serving layer.
Table update rules
Existing properties cannot be removed or modified in incompatible ways.
New versions can add properties if the referenced entity evolved compatibly.
Breaking schema changes are not permitted in the standard update flow.
This is a deliberate design choice to reduce downstream breakage.
Connector architecture

Connectors define how ETL reads from or writes to sources and destinations. They separate adapter type, adapter version, and adapter arguments. Connectors can be created, validated, monitored, and referenced by ID or name-version.

Supported connector types
Connector type	Main usage
File	Local or file-based ingest and output
Iceberg	Lakehouse read and write
Snowflake	Data warehouse integration
PostgreSQL	Relational source or destination
S3	Object-store read and write
Connector lifecycle states
State	Meaning
Pending	Created but not yet processed
Configuring	Being configured
Validating	Under validation
ValidationSucceeded	Validation completed successfully
ValidationFailed	Validation failed
Active	Operational
Deleting	Being deleted
Deleted	Permanently removed
Connector operational value
Connectors make source and target integration explicit and versioned.
They also create a reusable reference object that ETL templates can consume.
This makes pipelines more modular and more portable.
ETL template and instance model

Data Fabric uses a template-instance execution model. ETL templates define reusable pipeline blueprints. ETL instances provide parameter values, execution context, and scheduling. This is the central operating pattern for Data Fabric processing. It gives Cisco IQ a repeatable way to ingest and transform data across multiple applications instead of creating bespoke one-off pipelines per app.

ETL template structure
Template part	Purpose
metadata	Name, version, labels, classification
etl.config.type	batch or stream-like execution type vocabulary
graph.nodes	Sources, transforms, destinations
graph.edges	Data flow between nodes
ETL node types
Node type	Purpose
Source	Read from connector-backed input
Transform	Apply SQL or context transformations
Destination	Write to connector-backed output
ETL instance structure
Instance part	Purpose
metadata	Instance identity and classification
config.schedule	Cron schedule when used
config.parameters	Template variable assignments
config.events	Event-driven behavior, chaining, notifications
flow_control	Trigger spacing and debounce behavior
Scheduling model
Scheduling is configured only at the ETL instance level.
Templates define processing logic, not schedule.
Instances can run immediately if schedule is absent or blank.
Instances can also run on cron schedules.
Variable system
Data Fabric provides a rich variable and context model.
Template variables use ${VAR} syntax and resolve before execution.
Runtime variables use {{var}} syntax and resolve during execution.
DataFrame input allows values to flow between nodes by matching field names.
Context transforms persist or expose derived values.
Variable precedence
Priority	Source
1	Instance parameters
2	Instance context
3	Job context
Implicit ETL job context variables
Variable	Meaning
ETL.TEMPLATE_ID	Current ETL template ID
ETL.INSTANCE_ID	Current ETL instance ID
ETL.JOB_ID	Current ETL job ID
ETL.start_time	Current job start time
ETL.last_successful_start_time	Prior successful job start
ETL.last_successful_end_time	Prior successful job end
ETL.last_successful_created_at	Prior successful job creation time
Incremental processing pattern
The documented architecture repeatedly uses context variables and last-success timestamps for incremental loads.
This is important for scale, efficiency, and operational correctness.
It prevents every run from having to reprocess the full dataset.
Event-driven ETL

Data Fabric supports micro-batch event-driven ETL. These ETLs trigger on events rather than on ordinary cron schedules. The main documented event source is S3 object creation. Chaining between ETL instances is also supported.

Event-driven ETL key capabilities
Capability	Description
S3 event triggering	ETLs run when files arrive in S3
Debounce mode	Many events can accumulate before a single run
Field injection	Event values can populate node fields such as path
Runtime variable injection	Event data can be exposed to runtime context
ETL chaining	One ETL can emit completion events that trigger another
Notifications	Job lifecycle messages can publish to Message Service topics
S3 event integration model
S3 sends object creation events to an SQS queue.
The platform consumes those events.
The event is matched against the ETL instance configuration.
The object key is injected into the watched node field.
The ETL runs using the event-derived runtime payload.
SQS queue endpoints by environment
Environment	Region	Queue pattern
dev	US	cx-usw2-dev01-datafabric-sqs-etl-events
nprd	US	cx-usw2-nprd01-datafabric-sqs-etl-events
nprd	EMEA	cx-euc1-nprd01-datafabric-sqs-etl-events
nprd	APJC	cx-apse2-nprd01-datafabric-sqs-etl-events
prod	US	cx-usw2-prod01-datafabric-sqs-etl-events
prod	EMEA	cx-euc1-prod01-datafabric-sqs-etl-events
prod	APJC	cx-apse2-prod01-datafabric-sqs-etl-events
Event-chaining considerations
Event names are global, not naturally scoped by app or account.
Teams are encouraged to use descriptive event names to avoid collisions.
This is powerful, but it also creates an operational governance requirement.
ETL notifications
Data Fabric can publish structured ETL job notifications to a fully qualified Message Service topic.
Notification payloads include template and instance identifiers, deployment ID, app ID, account ID, job ID, start and end time, user-defined event names, runtime context, and metadata.
Why ETL notifications matter
Downstream apps can react to ETL completion without polling.
Platform operators can integrate data workflows with notification-driven automation.
It creates an explicit event boundary between data movement and application behavior.
BAQS as Data Fabric consumption layer

Business API Query Service (BAQS) is the GraphQL-based data consumption layer for Data Fabric. It exposes platform entities through GraphQL. It supports both query and mutation patterns. It maps GraphQL resolvers to Trino SQL or selected REST endpoints.

BAQS (Business API Query Service) -- Cross-domain connections: GraphQL/Trino data consumption layer on Data Fabric. Connects to: cx-engineering data architecture, glossary. Enables: all Cisco IQ applications querying Data Fabric entities (assets, assessments, support, AVF). Strategic layer: reduces app-specific backend code; supports IAM/RBAC-integrated data access. Long-term architecture convergence with UDM (model-to-consumption relationship). [See cx-engineering.md -> Data Fabric architecture section; glossary.md -> BAQS entry]

BAQS strategic role
BAQS makes data consumption simpler for application teams.
It lets teams publish data access without building custom backend services for every simple query pattern.
It becomes a shared access layer across multiple CX use cases.
It is strategically important because Cisco IQ applications do not each need their own custom backend query layer; the platform standardizes how data becomes application-accessible.
The documentation positions BAQS as the core data access layer for end-user experiences, developer tools, internal automation, common services, and even model context or training use cases.
BAQS benefits
Benefit	Meaning
Unified access	One GraphQL-facing layer across multiple datasets
Secure by default intent	Integrates with IAM and RBAC model
Less app-specific backend code	Some data exposure can happen declaratively
Flexible mapping	Resolver queries can use Trino SQL or REST
BAQS configuration structure
Section	Purpose
applicationId	App ownership identity
entities	GraphQL type definitions
query	Root query definitions
mutation	Data-modifying GraphQL operations
resolverQueries	SQL or REST implementations for queries and fields
BAQS query model
Root GraphQL queries map to SQL under resolverQueries.Query.
Nested relationship fields map under the corresponding entity type.
SQL must align returned column names to GraphQL field names, often by aliasing.
BAQS mutation limitation
Mutations executed through Trino-backed paths can only return Boolean success or failure results.
Richer mutation return values are not documented as available in the standard model.
This is an important limitation for teams expecting create-and-return behavior.
BAQS and UDM relationship
The material says BAQS entities are expected to link with UDM in the future.
That implies the long-term architecture is converging toward a tighter model-to-consumption relationship than is fully standardized today.
Data Fabric logs and monitoring

Data Fabric publishes ETL and connector metrics to Splunk. These metrics allow success-rate, duration, and connector-usage analysis. Data Fabric also has internal logs in the data-fabric namespace and API status surfaces. The platform treats data movement as an operational concern, not just a storage concern; monitoring is a first-class design consideration.

Core ETL metrics
Metric	Purpose
custom.etl_job_counter	Job execution events, status, duration, trigger type
custom.etl_connectors_counter	Connector usage by job, connector, type, and status
Data Fabric operational questions supported by metrics
What was the last successful run?
How often does a pipeline execute?
Which connectors are most used?
Which ETL instances are failing most often?
Which jobs are taking longer than average?
Operational monitoring patterns

The advanced Data Fabric documentation provides explicit monitoring patterns for operators to assess pipeline health:

ETL job success and failure rates
Connector health and usage
Pipeline health status
Duration and performance analysis
Last successful runs and missing metrics troubleshooting

These patterns reinforce that Cisco IQ treats the data platform as an operational system. Many Cisco IQ capabilities depend on trustworthy, fresh, and observable data movement rather than static datasets.

Data Fabric resource packaging model
When Data Fabric is used through Lifecycle, resources live under lifecycle/data_fabric/.
A commands.txt file dictates deployment order.
This is explicitly temporary until automatic diff-driven deployment becomes universal.
Resource types in lifecycle packaging
Resource type	Example
Connector	Source or target connection definition
DataModel	UDM package
Table	Entity or relationship-backed table
ETLTemplate	Reusable pipeline definition
ETLInstance	Bound pipeline execution config
Deletion plan architecture

Data Fabric includes a formal deletion-plan system to protect integrity. Deletion is planned before execution. Dependencies are modeled explicitly. Resources are locked during plan processing. The design distinguishes soft and hard dependencies.

Dependency model
Dependency type	Meaning	Example
DEPENDS_ON	Soft dependency	ETL template depends on connector or table
MUST_HAVE	Hard dependency	Table must have data model
Deletion order
ETL Instance
ETL Template
Table
Connector
Data Model
Why deletion planning matters
It prevents orphaned references.
It supports safer cleanup in complex graphs.
It creates an audit trail and rollback-aware process.
It is a marker of platform maturity in the data plane.
Cloud Data Fabric architecture
Topic	Cloud model
Runtime	EKS and managed AWS services
Storage	S3 and Iceberg-focused lakehouse patterns
Compute	Spark plus orchestrated ETL management
Consumption	Trino and BAQS
Eventing	S3, SQS, Message Service
Ops	Splunk metrics, API visibility, lifecycle-based deployment
On-prem Data Fabric architecture
Topic	On-prem model
Deployment form	Single-node CXUE patterns and bundle-wrapped integration are explicitly referenced
Integration pattern	values-on-prem.yaml routes to shared platform services
Shared dependencies	PostgreSQL plus AGE, Kafka, MinIO, Trino, Vault, Redis, OpenSearch
Packaging choice	Bundle method is documented as mandatory in current project guidance
Operational constraints	Air-gapped image preload, finite OVA resources, selective component graduation

The on-prem stack is explicitly enumerated as: Kafka, MinIO, PostgreSQL plus Apache AGE, Trino, Spark, Airflow, Redis, and OpenSearch. The current on-prem evolution follows a path from single-virtual-machine form factors toward multi-node and High Availability (HA) patterns. Some on-prem platform work remains in transition: release packaging gaps, Kubernetes Event-Driven Autoscaling (KEDA) or autoscaling dependency concerns, and unresolved event-driven coordination clarity are active project-state signals.

On-prem versus cloud comparison
Dimension	Cloud	On-prem
Primary substrate	AWS managed services and EKS	CXUE platform services and OVA-based delivery patterns
Object storage	S3	MinIO in current project guidance
Graph backend	PostgreSQL, catalog, Trino, app services	PostgreSQL plus AGE explicitly replaces ArangoDB
Workflow orchestration	Spark and ETL management	Airflow with KubernetesExecutor marked complete in on-prem Data Fabric skill docs
Lifecycle CLI role	Standard part of SaaS docs	Deprioritized for some on-prem demo paths
Maturity signal	Broadly documented and operationalized	Real, but more transitional and project-specific
Key APIs and endpoints
API or endpoint pattern	Purpose
/data-fabric/v1alpha/catalog/dataModels/entities/{id}	List entity metadata
/data-fabric/v1alpha/catalog/dataModels/types/{id}	List type metadata
/data-fabric/v1alpha/catalog/dataModels/relationships/{id}	List relationship metadata
/etltemplates	CRUD for ETL templates
/etlinstances	CRUD for ETL instances
/etlinstances/{id}/jobs	Job monitoring
/etlinstances/{id}/trigger	Manual execution
/deletionPlans	Safe deletion planning
Major Data Fabric design choices and decision log
Decision area	Decision	Why it matters	Current implication
Shared data model	UDM is the canonical schema framework	Standardizes definitions across apps	Better reuse and governance
Storage default	Iceberg-backed lakehouse is the default table model	Supports durable and scalable analytical storage	Consumption clones needed for low-latency relational patterns
Consumption pattern	BAQS and Trino form the main shared query layer	Avoids one-off app backends for common data access	GraphQL becomes a first-class app interface
Event-driven data movement	Micro-batch event-triggered ETL is supported	Enables near real-time ingestion	Adds S3 and SQS coordination requirements
Safe cleanup	Deletion plan before delete	Protects dependency integrity	Slower but safer lifecycle operations
On-prem integration	Bundle method mandatory in current on-prem Data Fabric guidance	Simplifies integration into CXUE umbrella chart model	Signals stronger platform standardization for on-prem deployments
Graph backend	ArangoDB replaced by PostgreSQL plus AGE	Simplifies stack and consolidates backend direction	Important on-prem architectural shift
On-prem demo path	Demo Path B selected without Lifecycle CLI	Higher near-term delivery success in that context	On-prem operational model not identical to SaaS lifecycle flow
Component maturity	Some components remain in debug_services until graduation	Reduces risk of premature hardening claims	Release OVA gaps still matter
Workflow orchestration	Airflow with KubernetesExecutor marked COMPLETE in on-prem Data Fabric skill docs	Enables orchestrated ETL processing on-prem	On-prem orchestration layer is operational
Naming conventions	Strict naming context rules: external IDs use kebab-case (data-fabric), programmatic use snake_case (data_fabric), protocol-constrained tokens use no separator (datafabric)	Prevents integration errors across layers	All teams building on Data Fabric must follow naming context rules
Data Fabric current risks and open issues
Issue	Status reading
KEDA and autoscaling gaps in on-prem guidance	Active concern in plugin corpus
Release OVA gap for some components	Active concern in plugin corpus
Event-driven coordination clarity	Active architecture concern in plugin corpus
Full lifecycle parity in on-prem	Not yet complete
Quality verification tooling inside Data Fabric	No native quality-check tool documented
Data Fabric and Cisco IQ applications
Assets depends on searchable data store and multi-tenancy for data access.
Assessments depend on Data Fabric tables, BAQS, and event-based processing.
AI-assisted experiences depend on Data Fabric as a source of grounded context and training or model context.
On-prem asset app and connector patterns explicitly depend on Data Fabric parity work.
Data Fabric and CX offers
For support and assessment-oriented offers, Data Fabric is the layer that turns telemetry and source-system data into application-ready insights.
It is therefore part of the offer-enablement chain rather than an isolated infrastructure component.
CXPM can define data-rich use cases only if Cisco IQ has a shared data platform to support them.
CX Engineering uses Data Fabric and BAQS to avoid rebuilding ingestion and query patterns inside every application.
CX Delivery and on-prem customers benefit because the same service runtime can support both cloud and localized deployment modes.
Data Fabric executive interpretation

Data Fabric is best understood as Cisco IQ's shared intelligence-grade data substrate. It combines schema governance, pipeline execution, storage, and app-facing access into one platform domain. Its importance is strategic because it underpins asset intelligence, assessment workflows, troubleshooting, partner motions, and AI grounding. It is not just a storage layer but the reason Cisco IQ can support support-oriented experiences, professional-services applications, AI assistants, and hybrid deployments with consistent, governed, observable data movement.