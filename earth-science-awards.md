# CloudBank Research: Earth Science awards

*Data pulled from the ACCESS current-projects API on 2026-12-02. Award selection and themes come from
[cloudbank-earth-science.ipynb](cloudbank-earth-science.ipynb); the per-award text below was written
from each award's public abstract.*

## Summary

- **28 of 281** active CloudBank Research awards (10%) are Earth-science projects, receiving
  **$266,995 of $1,953,038** in CloudBank Research dollars (14%). By tier: 2 Accelerate, 14 Discover,
  12 Explore, 0 Maximize.
- **The field-of-study label undercounts Earth science.** 18 awards carry an Earth or environmental
  `fos` label. Another 10 were found only by reading the abstract. They are filed under *Computer
  Science*, *AI and Intelligent Systems*, *Software Engineering*, *Other CIS* or *Other social
  sciences*. Examples include PaleoPAL (paleoclimate), IEDA2 (geochemistry data), wildfire
  evacuation agents, OpenEarthscape and earthaccess.
- **Three awards carry an Earth-science label without Earth-science content.** EES260073 (agentic
  HPC workflows), EES260044 (deep-learning particle image velocimetry) and EES260114 (citizen-science
  methods) are listed below for completeness.
- **Dominant themes** (an award can have several): geoscience data and cyberinfrastructure (10);
  atmosphere, weather and climate (9); remote sensing and Earth observation (8); ecosystems (8);
  oceans (7); hydrology (7); natural hazards (4); solid Earth (3); surface processes (3);
  paleoclimate (2).
- **What the money is mostly for.** Most of these awards don't run a single large research
  computation. Typical uses:
  - **Shared community platforms:** JupyterHubs (CryoCloud, EarthscapeHub, UW eScience outreach hubs,
    Wildfire Commons, CAPTIVATE-KY).
  - **Data infrastructure:** IEDA2, Neotoma, R2R, DeCODER, NCAR GDEX/OSDF.
  - **Training events:** hackathons and data challenges.
  - **AI/LLM agents for geoscience workflows**, a fast-growing cluster: PaleoPAL, earthaccess agents,
    geospatial agents, wildfire evacuation agents, ARL-Sys.
- **Cloud provider is usually unknown.** Public ACCESS metadata records only the CloudBank dollar
  amount. Only **6 of 28** abstracts name a provider:
  - AWS in 5
  - Azure in 3
  - Google Cloud in 3
  - IBM Cloud in 1

  Named services include Amazon Bedrock, AWS Lambda, Azure VMs, object storage, PostGIS,
  Zarr/Icechunk, spot instances and AI coding assistants (Amazon Q, Gemini Code Assist, GitHub
  Copilot). Several awards pair CloudBank with ACCESS HPC/cloud resources such as Jetstream2,
  NCSA Delta and Purdue Anvil; these are noted per award.
- **The data is close to the cloud.** A recurring motivation is running compute in the same region
  as public cloud-hosted archives, for example:
  - NASA Earthdata in AWS us-west-2
  - Sentinel-1/NISAR
  - Landsat in GCP
  - NCAR GDEX

## How to read the entries

- **Motivation:** the problem the award addresses.
- **Hypothesis:** marked *Stated* when the abstract gives a testable claim. Otherwise it is
  *Implicit*: the working premise the project rests on, inferred from the abstract.
- **Cloud resources:** only what the abstract says. "Not specified" means the abstract names no
  provider or service.

---

## Accelerate

### CIS260937: IEDA2, Next-Generation Interoperable Data Infrastructure for Geoscience Sample Data (EarthChem, LEPR/traceDs, SESAR)
Kerstin Lehnert, Columbia University · **$37,500** · 2026-05 to 2027-07 · fos: *Other Computer and Information Sciences* · Themes: solid Earth; geoscience data

1. **Motivation:** Researchers worldwide rely on 15+ years of NSF-supported geochemistry,
   petrology and mineralogy sample data systems (EarthChem, LEPR/traceDs, SESAR). These need to be
   re-engineered into one interoperable infrastructure.
2. **Hypothesis (implicit):** Unifying these sample-data systems into a single interoperable
   platform will improve access to and reuse of geoscience sample data.
3. **Cloud resources:** Provider and services not specified. The likely use is hosting data
   services and repositories.

### CIS262351: Scaling Constrained Agentic AI for Wildfire Evacuation
Yue Zhao, University of Southern California · **$5,000** · 2026-11 to 2027-11 · fos: *AI and Intelligent Systems* · Themes: natural hazards

1. **Motivation:** Turn fire-accessibility forecasts and evacuation plans for the Los Angeles
   wildland-urban interface into guidance for emergency coordinators and residents. Every
   recommendation must be provably feasible.
2. **Hypothesis (implicit):** LLM agents fine-tuned for constrained decoding over an optimizer's
   feasible action set can give useful evacuation guidance without constraint violations. The test
   uses 1,500 retrospective scenarios from the Palisades and Eaton fires (January 2025) and 5,000
   concurrent simulated resident sessions.
3. **Cloud resources:**
   - CloudBank: a small exchange covering **closed-model (commercial LLM API) baselines**.
   - ACCESS: NCSA Delta GPU/DeltaAI for fine-tuning open-weight 8B to 70B LLMs; Delta CPU for
     optimizer re-solves; a Jetstream2 GPU instance for demo endpoints.

## Discover

### CIS261334: PaleoPAL, an AI Research Assistant for Paleoclimatology
Deborah Khider, University of Southern California · **$22,844** · 2026-07 to 2027-12 · fos: *AI and Intelligent Systems* · Themes: paleoclimate; climate; geoscience data

1. **Motivation:** Paleoclimate researchers need fast access to many datasets and methods, plus
   help choosing, applying and interpreting techniques correctly.
2. **Hypothesis (implicit):** A RAG-augmented LLM assistant grounded in paleoclimate data,
   software, methods and literature can speed up real paleoclimate research. The test cases are
   three studies: ENSO over the last 10,000 years, climate tipping-point precursors, and low-cost
   empirical climate projections.
3. **Cloud resources:** LLMs with retrieval-augmented generation, delivered as a Jupyter Notebook
   assistant. CloudBank provider not specified. ACCESS: Jetstream2 GPU.

### EES260134: Law of Stress Transfer and Earthquake Dynamics in a Fault Network via Computational Graph Discovery
Birendra Jha, University of Southern California · **$22,046** · 2026-07 to 2027-09 · fos: *Geology and Solid Earth Sciences* · Themes: solid Earth; remote sensing

1. **Motivation:** Heavily faulted basins respond to earthquakes and fluid injection or extraction
   through fault-to-fault stress transfer. Existing geological models can't capture these
   network-level dynamics.
2. **Hypothesis (stated):** Reduced-order governing equations discovered with Computational Graph
   Discovery and Gaussian Process kernels can capture stress evolution in fault networks. They
   would be orders of magnitude faster than direct numerical simulation and reveal the multiphysics
   effects of fluid injection and extraction. Study region: Southern Permian Basin, Netherlands.
3. **Cloud resources:** Not specified. The workload is training an AI model on satellite, seismic,
   geodetic and subsurface data.

### SOC260049: JupyterHubs for Outreach and Training Events Focused on Cloud-Native Workflows
Scott Henderson, University of Washington · **$18,750** · 2026-06 to 2027-06 · fos: *Other social sciences* · Themes: remote sensing; ecosystems; geoscience data

1. **Motivation:** Hands-on, supported workshops are the most effective way to get researchers
   using cloud computing. Pre-configured hubs let them focus on analysis rather than infrastructure.
2. **Hypothesis (implicit):** JupyterHubs placed in the same datacenters as large public archives
   help scientists reach results faster and learn cloud-native patterns such as moving compute to
   data and fault tolerance on spot instances. Target: 7+ workshops for 500+ scientists. Example
   archives:
   - NASA Earthdata in AWS us-west-2
   - Common Crawl in us-east-1
   - Landsat in GCP
3. **Cloud resources:**
   - **AWS** (us-west-2, us-east-1) and **Google Cloud**; JupyterHubs in at least 3 datacenters
   - **Spot instances**
   - **Amazon Bedrock** LLMs through **Jupyter AI**

### EES260082: Advancing Cloud Accessibility and Best Practices to Support Geoscience Research (CryoCloud)
Tasha Snow, University of Maryland · **$18,750** · 2026-05 to 2027-05 · fos: *Other Earth and Environmental Sciences* · Themes: geoscience data

1. **Motivation:** Geoscientists shouldn't have to become cloud engineers to work in the cloud.
   CryoCloud already supports 850 trained scientists and developers.
2. **Hypothesis (implicit):** A persistent, free, easy-entry community JupyterHub plus shared best
   practices makes geoscience cloud workflows more accessible and more cost-efficient.
3. **Cloud resources:** Operating costs for the CryoCloud **JupyterHub**: daily workloads plus
   workshop and hackathon infrastructure. Provider not specified in the abstract.

### EES260047: DeCODER, Democratized Cyberinfrastructure for Open Discovery to Enable Research
Christine Kirkpatrick, UC San Diego · **$18,750** · 2026-03 to 2027-03 · fos: *Geophysics and Geochemistry* · Themes: oceans; surface processes; ecosystems; geoscience data

1. **Motivation:** Geoscience data and tools are scattered across many repositories and are hard
   to discover and reuse across domains.
2. **Hypothesis (implicit):** Standardizing metadata with "science-on-schema" (extending EarthCube
   GeoCODES) lets search engines and APIs index datasets, tools and notebooks across facilities.
   That enables cross-domain discovery for ecological forecasting, earth-surface processes and
   deep-ocean observing.
3. **Cloud resources:** Provider not specified. Workloads:
   - repository crawling and ingestion pipelines
   - indexing and graph-building
   - periodic large-scale re-indexing
   - schema validation
   - analytics, testing and development environments

### EES260037: CAPTIVATE-KY
Hunter Brogna, Kentucky Science & Technology Corporation · **$18,750** · 2026-02 to 2027-02 · fos: *Climate and Global Dynamics* · Themes: climate

1. **Motivation:** Kentucky lacks shared infrastructure to coordinate climate and environmental
   (C&E) research and education.
2. **Hypothesis (implicit):** A dedicated C&E science gateway (the CAPTIVATE Databank) will improve
   coordination of environmental-resilience research and education across the state. Planned
   components: data search with links to KGS and Mesonet, notebooks, collaboration tools and K-12
   lesson plans.
3. **Cloud resources:** Web portal hosting, **Jupyter Notebooks** and **RStudio**, with compute and
   storage to grow later toward an "AI Data Analytics-Ready System." Provider not specified.

### CIS260990: FaaSr, Cloud-native Event-driven Function-as-a-Service Workflows in R
Renato Figueiredo, Oregon State University · **$13,493** · 2026-06 to 2027-06 · fos: *Software Engineering, Systems, and Development* · Themes: ecosystems (ecological forecasting, lakes and reservoirs)

1. **Motivation:** Environmental scientists mostly work in R. FaaS platforms don't support R
   natively, and each platform has its own interface, so ecologists can't easily use serverless
   computing.
2. **Hypothesis (implicit):** A unified R package that maps DAG workflows onto multiple FaaS
   back-ends makes event-driven ecological forecasting cheaper and more scalable. Lakes and
   reservoirs serve as the testbed.
3. **Cloud resources:**
   - **AWS Lambda**, **IBM Cloud Functions**, OpenWhisk and GitHub Actions
   - **Cloud object storage** for data exchange between functions

### EES250179: R2R Academic Research Fleet Data Management
Karen Stocks, UC San Diego · **$11,909** · 2025-12 to 2027-11 · fos: *Oceanography and Ocean Sciences* · Themes: oceans

1. **Motivation:** Underway data from US research vessels is costly to collect and has to be
   preserved and kept accessible across the whole fleet.
2. **Hypothesis (implicit):** Moving the Rolling Deck to Repository (R2R) metadata database and API
   to the cloud improves data storage and access for the fleet.
3. **Cloud resources:** Hosted metadata **database**, data storage and access testing, an **API**,
   and an evaluation of other managed cloud services. Provider not specified.

### BIO260058: Global Dryland Intermittent Streams Dynamic Analysis
Wenzhe Jiao, Texas A&M University · **$11,511** · 2026-02 to 2027-02 · fos: *Ecology* · Themes: hydrology; remote sensing; ecosystems; hazards

1. **Motivation:** Dryland rivers and streams contribute disproportionately to the carbon cycle,
   but how they change across space and time is unknown.
2. **Hypothesis (implicit):** Big-data remote sensing combined with geospatial AI can map how
   intermittent dryland streams change over time. That would inform water-resource management and
   drought and flood preparedness.
3. **Cloud resources:** CloudBank provider not specified. ACCESS: Jetstream2 CPU, GPU and 20 TB of
   storage.

### EVE250014: Enabling Smart Cities in Coastal Regions of Environmental and Industrial Change
Michelle Hummel, University of Texas at Arlington · **$11,200** · 2025-11 to 2027-12 · fos: *Environmental Engineering* · Themes: air and water quality; coasts

1. **Motivation:** Communities on the Texas Gulf Coast need real-time access to air- and
   water-quality sensor data, and the project needs to move off a privately managed server.
2. **Hypothesis (implicit):** A cloud-hosted dashboard can show air and water quality trends, help
   identify industrial contributors under specific weather conditions, and help assess the impacts
   of new industrial development. Community feedback will shape it as part of a sociotechnical
   network study.
3. **Cloud resources:** **Microsoft Azure**:
   - reserved **VMs with static IPs** (database and web services)
   - **storage disks** for time-series sensor data
   - **bandwidth** for public dashboard access

### CIS260827: Post-Disaster Community Self-Reliance via Robust Communication and Information-Resource Sharing
Kurtis Heimerl, University of Washington · **$2,915** · 2026-04 to 2027-04 · fos: *Computer Science* · Themes: natural hazards

1. **Motivation:** After disasters, communities share resources peer-to-peer to fill gaps that
   emergency agencies can't. Two Washington State communities (one urban, one rural) want to make
   that sharing more effective.
2. **Hypothesis (stated):** "Social network structures affect the optimality and stability of
   information-resource sharing."
3. **Cloud resources:** Not specified. Components include off-grid community networks and the
   "Dynamic Map your Neighborhood" application.

### EES260237: Reproducible AI Agents for Geospatial Research and Teaching
Alexander Bradley, Washington University in St. Louis · **$2,500** · 2026-11 to 2027-11 · fos: *Other Earth and Environmental Sciences* · Themes: remote sensing

1. **Motivation:** Students and faculty want faster, more accurate geospatial analysis using cloud
   data.
2. **Hypothesis (stated as a question):** Can AI agents improve the speed and accuracy of
   geospatial analysis? The project compares agent-assisted with scripted workflows on output,
   reproducibility, runtime and cost, including in a student "Earth Data Challenge."
3. **Cloud resources:** **AWS**:
   - scheduled **CPU and GPU jobs** (deterministic tools and **foundation-model** workflows)
   - **object storage**
   - a **PostgreSQL/PostGIS** catalog
   - an automated monitor that runs when new imagery arrives

### CIS260555: Cloud-Gap Filling and Surface Reflectance Reconstruction Using EO Foundation Models
Rajat Shinde, University of Alabama in Huntsville · **$2,000** · 2026-04 to 2027-04 · fos: *Applied Computer Science* · Themes: remote sensing; land cover; climate; hydrology; coasts

1. **Motivation:** Clouds leave large gaps in optical satellite time series, especially in the
   tropics, coastal zones and monsoon regions. The gaps degrade downstream products and the
   accuracy of EO foundation models: accuracy can drop by about 35% when cloud cover exceeds 50%.
2. **Hypothesis (implicit):** Pre-trained EO foundation models such as Prithvi-EO-2.0 can rebuild
   cloud-obscured reflectance from multi-temporal context. They are tested zero-shot first, then
   fine-tuned, and should beat classical gap-filling under long cloudy periods.
3. **Cloud resources:** CloudBank provider not specified. ACCESS: Jetstream2 CPU, GPU and Large
   Memory, plus 15 TB of storage.

### EES260073: ARL-Sys, a Hierarchical Agentic Framework for Autonomous Scientific Workflow Synthesis on HPC ⚠️ *labeled Earth Science, content is CS*
Wenqian Dong, Oregon State University · **$1,000** · 2026-04 to 2027-04 · fos: *Climate and Global Dynamics* · Themes: none matched

1. **Motivation:** Configuring, running and debugging multi-stage scientific workflows on HPC slows
   domain scientists down and wastes allocated compute.
2. **Hypothesis (implicit):** Multi-agent reinforcement learning, initialized from the runtime
   traces of the existing MARGE LLM agents, can learn across runs to jointly generate workflow DAGs
   and placement policies, improving on purely reactive agents.
3. **Cloud resources:** **LLM agents** on HPC and "cloud HPC." CloudBank provider not specified.
   ACCESS: Jetstream2 GPU.

## Explore

### EES260100: Neotoma Paleoecology Database
John Williams, University of Wisconsin–Madison · **$7,908** · 2026-05 to 2027-07 · fos: *Geology and Solid Earth Sciences* · Themes: paleoclimate; geoscience data; biodiversity

1. **Motivation:** Global-change research needs the large, diverse fossil record assembled,
   standardized and made openly accessible. Neotoma is hitting bottlenecks as its data and users
   grow.
2. **Hypothesis (implicit):** Better ingest and curation tools will let Neotoma scale to more data
   and new communities, including AI/ML users. Planned tools:
   - the DataBUS bulk uploader (with ORCID sign-in and LiPD format support)
   - an Embargo Manager
   - a vocabulary and taxonomy manager
   - Science-on-Schema and DataCite metadata
3. **Cloud resources:** Not specified. The likely use is database and service hosting.

### EES260094: Inclusive Cyberinfrastructure and Machine Learning Training to Advance Water Science Research
Vidya Samadi, Clemson University · **$6,000** · 2026-05 to 2027-12 · fos: *Hydrology and Water Resources* · Themes: hydrology

1. **Motivation:** Water-science curricula and communities haven't kept pace with ML, cloud and
   open-science cyberinfrastructure.
2. **Hypothesis (implicit):** Recurring two-week immersive hackathons and open CI modules,
   distributed through CUAHSI's 130+ member universities, will broaden adoption of advanced
   computational water science and diversify participation.
3. **Cloud resources:** Cloud compute for hackathons and training. CloudBank provider not
   specified. ACCESS: Jetstream2 CPU and GPU.

### EES260228: Automated Calibration Package for the Atlantis Ecosystem Model
Hem Nalini Morzaria-Luna, Intercultural Center for the Study of Deserts and Oceans · **$5,000** · 2026-11 to 2027-11 · fos: *Oceanography and Ocean Sciences* · Themes: oceans; marine ecosystems

1. **Motivation:** Atlantis marine ecosystem models, used worldwide for fisheries and conservation
   management, are slow and laborious to calibrate.
2. **Hypothesis (stated):** ML-based calibration with the `atlantiscalibrar` package, generalized
   from the Puget Sound model to every Atlantis model, cuts calibration time by about 75% and
   speeds the path from science to management.
3. **Cloud resources:** Commercial-cloud **virtual machines** (Linux, multi-core, high memory) and
   **storage**. Provider not specified.

### EES260165: Multi-frequency Satellite Radar for Global Mountain Snowmelt Timing
Eric Gagliano, University of Washington · **$5,000** · 2026-08 to 2027-08 · fos: *Hydrology and Water Resources* · Themes: snow hydrology; remote sensing; geoscience data

1. **Motivation:** Over a billion people depend on mountain snowmelt. Outside a few instrumented
   basins, the timing of runoff onset is poorly known.
2. **Hypothesis (stated):** L-band (NISAR) and C-band (Sentinel-1) SAR interact differently with
   wet snow, so combining them should better separate snowmelt phases and detect melt beneath tree
   canopies. The project also tests whether a continuously updating wet-snow product is feasible.
3. **Cloud resources:**
   - about 5 TB of **object storage** for a versioned **Zarr/Icechunk** archive
   - burst **VM** capacity for hundreds of concurrent workers
   - compute co-located with input imagery already in cloud object storage
   - an interactive map served from object storage

   Provider not specified. The Sentinel-1 and NISAR archives are on AWS.

### EES260069: Wildfire Commons Data Challenges
Ilkay Altintas, San Diego Supercomputer Center · **$5,000** · 2026-04 to 2027-04 · fos: *Other Earth and Environmental Sciences* · Themes: remote sensing; landscapes; wildfire hazards

1. **Motivation:** Wildland-fire data challenges for 50 to 100 participants need far more compute
   than personal machines provide.
2. **Hypothesis (implicit):** Giving participants hands-on, cloud-scale access to geospatial,
   remote-sensing and LiDAR wildfire data through a portal will advance wildfire modeling,
   prediction and decision support.
3. **Cloud resources:**
   - **Jupyter notebooks** through the WildfireCommons.org / National Data Platform portal
   - large-memory nodes (128 to 256 GB RAM) and 32 to 64 core shared-memory machines
   - **GPU** for ML (10 to 20 GPU hours per participant)
   - 20 to 40 GB of persistent storage per participant

   Provider not specified.

### EES260044: Deep Learning-based Particle Image Velocimetry ⚠️ *fluid mechanics, labeled Hydrology*
Ben Yu, University of Wisconsin–Milwaukee · **$5,000** · 2026-03 to 2027-03 · fos: *Hydrology and Water Resources* · Themes: none matched

1. **Motivation:** Cross-correlation PIV has limits in spatial resolution, noise sensitivity and
   efficiency, especially for turbulent and multiphase flows.
2. **Hypothesis (implicit):** Neural networks such as CNNs, RAFT optical flow and PINNs, with
   physics constraints (continuity, vorticity), will estimate velocity fields more accurately and
   robustly than classical PIV. They are validated against DNS and experimental benchmarks.
3. **Cloud resources:** **GPU** nodes for training, hyperparameter search and inference (PyTorch,
   CUDA). Provider not specified.

### EES260114: Evaluating, Designing, and Improving Participatory Science Practice ⚠️ *citizen-science methods, labeled Earth Science*
Brandon Budnicki, Colorado State University · **$4,000** · 2026-06 to 2027-06 · fos: *Other Earth and Environmental Sciences* · Themes: none matched

1. **Motivation:** Improve participatory (citizen) science on CitSci.org in three areas: location
   privacy, protocol design and participant contributions.
2. **Hypothesis (implicit):**
   - A new location-blurring method can protect participant privacy.
   - ML on LLM embeddings of 15,975 protocol questions can give real-time feedback on protocol
     design.
   - MCMC models can predict how long participants take to submit observations.
3. **Cloud resources:** About 80% of the allocation goes to **AI coding agents** that translate the
   privacy library between Python, R, PHP and JavaScript. Options listed:
   - **Amazon Bedrock** or **Amazon Q Developer** (AWS)
   - **Gemini Code Assist** or Google Antigravity (GCP)
   - **GitHub Copilot** (Azure)

   Hugging Face LLM embeddings need **GPU** (Purdue Anvil GPU is also mentioned).

### CIS262207: Improving Earth Science AI-Assisted Workflows with earthaccess
Luis Lopez, University of Colorado Boulder · **$3,500** · 2026-10 to 2027-10 · fos: *AI and Intelligent Systems* · Themes: remote sensing; geoscience data

1. **Motivation:** AI agents working with NASA Earth science data often pick inefficient,
   download-heavy access patterns, which wastes money.
2. **Hypothesis (implicit):** Agents given better tools will recommend cheaper access paths that
   avoid downloading data, and that should lower NASA's data-access costs. The tools include data
   taxonomies, service discovery and virtual datasets. They are benchmarked against known efficient
   workflows.
3. **Cloud resources:** Cloud compute for large-scale metadata queries, service discovery and live
   tests of lazy querying, virtual datasets and chunk-aware streaming against NASA ARCO
   cloud-optimized data. Also used for agent execution, logging and metrics. Provider not named,
   but NASA Earthdata lives in AWS us-west-2.

### CIS260997: Bayesian Inverse Methods and Scientific ML in Earth System Models via Universal Differentiable Programming
Patrick Heimbach, University of Texas at Austin · **$2,582** · 2026-05 to 2027-05 · fos: *Software Engineering, Systems, and Development* · Themes: climate; oceans; ice

1. **Motivation:** Earth system models need derivative information for Bayesian inference, data
   assimilation and SciML, but mostly lack general-purpose automatic differentiation.
2. **Hypothesis (implicit):** A general-purpose AD framework in Julia can handle both large Earth
   system models and SciML algorithms. That would enable hybrid Bayesian inversion, surrogate
   training and UQ. Flagship applications: the CliMA ocean GCM and an ice-flow model.
3. **Cloud resources:** Not specified. The abstract highlights heterogeneous hardware: CUDA, ROCm,
   oneAPI, ARM and **TPUs**.

### CIS261336: OpenEarthscape, Cyberinfrastructure for Modeling and Simulation in the Earth-Surface Sciences
Gregory Tucker, University of Colorado Boulder · **$2,087** · 2026-07 to 2027-09 · fos: *Software Engineering, Systems, and Development* · Themes: surface processes; hydrology; solid Earth; geoscience data

1. **Motivation:** Earth-surface science relies more and more on simulation models, which are
   hard to install, couple and run efficiently.
2. **Hypothesis (implicit):** An integrated, community suite will lower barriers to model-data
   integration across nine geoscience frontiers. The suite includes:
   - the EarthscapeHub JupyterHub
   - a parallel/coupling extension of the Basic Model Interface
   - better I/O and visualization libraries
   - a web simulator
3. **Cloud resources:** Hosting for the **EarthscapeHub JupyterHub** and the web-hosted
   OpenEarthscape Simulator. Provider not specified.

### EES260164: Tropical Cyclone-Induced SST Cooling and AI Intensity Forecast Errors
Cong Gao, Princeton University · **$1,000** · 2026-08 to 2027-08 · fos: *Atmospheric Sciences* · Themes: weather; oceans

1. **Motivation:** AI weather models such as Google DeepMind's WeatherNext Cyclones have greatly
   improved tropical-cyclone forecasts, but the physical causes of their remaining intensity errors
   aren't understood.
2. **Hypothesis (stated):** Stronger cyclone-induced sea surface temperature cooling is associated
   with systematic overprediction of intensity, and weaker cooling with underprediction. The test
   uses cases with small track errors.
3. **Cloud resources:** Processing of large ensemble-forecast and SST datasets. CloudBank provider
   not specified. ACCESS: Purdue Anvil AI (GPU) and Anvil CPU.

### EES240103: Integrating NSF NCAR's Data Infrastructure with the Open Science Data Federation (OSDF)
Riley Conroy, NSF NCAR · **$1,000** · 2024-08 to 2027-04 · fos: *Atmospheric Sciences* · Themes: climate; geoscience data

1. **Motivation:** Show how NCAR's Geoscience Data Exchange (GDEX) data can be used through OSDF on
   many compute platforms, and find infrastructure gaps. Part of the NSF National Discovery Cloud
   for Climate.
2. **Hypothesis (implicit):** OSDF/PelicanFS can deliver GDEX data efficiently to cloud-native
   environments. Benchmarking reference workflows across platforms will expose performance
   bottlenecks for OSDF developers.
3. **Cloud resources:**
   - **AWS, Azure and GCP** through CloudBank, to benchmark OSDF/PelicanFS ingestion in cloud-native
     environments
   - ACCESS: Jetstream2, TACC Stampede3 and Ranch tape storage
