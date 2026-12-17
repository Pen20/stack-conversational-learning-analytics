# End-to-End Data Science and AI with Databricks

### Synthetic Data Generation, Lakehouse Engineering and Conversational Analytics

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Databricks](https://img.shields.io/badge/Databricks-FF3621?logo=databricks&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?logo=mysql&logoColor=white)
![Delta Lake](https://img.shields.io/badge/Delta_Lake-003366)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)
![Artificial Intelligence](https://img.shields.io/badge/Artificial_Intelligence-412991)
![Data Governance](https://img.shields.io/badge/Data_Governance-228B22)

## Project Overview

STACK AI Conversational Analytics is an end-to-end Data Science
and Artificial Intelligence platform designed to transform
mathematics assessment data into structured, interactive and
conversational analytical insights.

The project integrates probabilistic data generation, automated
data validation, Databricks Lakehouse architecture, SQL analytics,
data governance, interactive visualisation and conversational AI
within a unified analytical workflow.

The implementation demonstrates how modern data platforms can
support domain-specific analytical applications while maintaining
data provenance, reproducibility and responsible AI principles.

> This demonstration uses independently simulated assessment data
> and illustrative mathematical diagnostic cases. No confidential
> institutional student records are distributed or used by the
> demonstration application.

## Video Demonstration

Watch the two-minute demonstration of the STACK AI
Conversational Analytics platform.

[![Watch the demonstration](assets/screenshots/application/01_assessment_overview.png)](assets/videos/demo.mp4)

[Download or view the demonstration video](assets/videos/demo.mp4)

## System Architecture

```mermaid
flowchart TD
    A[Probabilistic Data Generation] --> B[Automated Data Validation]
    B --> C[CSV and Parquet Datasets]
    C --> D[Bronze Layer - Data Ingestion]
    D --> E[Silver Layer - Data Transformation]
    E --> F[Gold Layer - Analytical Tables]

    F --> G[Databricks SQL Warehouse]
    F --> H[Databricks Genie]

    G --> I[Interactive Analytics]
    H --> J[Conversational AI Assistant]

    I --> K[Streamlit Application]
    J --> K

    L[Unity Catalog and Data Governance] -.-> D
    L -.-> E
    L -.-> F
    L -.-> H
```

## Technical Capabilities

| Domain | Implementation |
|---|---|
| Data Science | Probabilistic modelling, statistical analysis and exploratory data analysis |
| Data Engineering | Data ingestion, transformation and analytical data modelling |
| Lakehouse Architecture | Bronze, Silver and Gold layers using Delta Lake |
| Data Governance | Unity Catalog, data provenance and controlled access |
| Artificial Intelligence | Databricks Genie, natural language analytics and Text-to-SQL |
| Business Intelligence | Interactive dashboards and analytical visualisation |
| Data Quality | Automated structural validation and consistency checks |
| Software Engineering | Modular Python services, SDK integration and Streamlit |
| Responsible AI | Data confidentiality, transparency and analytical limitations |

## 1. Probabilistic Data Generation

The demonstration dataset is generated independently using
a probabilistic simulation framework.

The original demonstration dataset contains:

- 500 fictional students
- 3,000 assessment responses
- Six mathematics questions
- Five Newman error categories
- 30 independent illustrative diagnostic cases

The generation process incorporates:

- Latent student ability modelling
- Question-specific difficulty parameters
- Logistic achievement probabilities
- Binomial assessment score generation
- Conditional error generation
- Weighted sampling of error categories
- Reproducible random seeds

### Mathematical Modelling

![Probabilistic Model](assets/screenshots/application/05_probabilistic_model.png)

The simulation parameters are illustrative design choices.
They are not estimates fitted to confidential student data.

## 2. Databricks Lakehouse Architecture

The platform implements a Medallion Architecture using
Databricks and Delta Lake.

| Layer | Responsibility |
|---|---|
| Bronze | Ingestion and preservation of demonstration source data |
| Silver | Cleaning, transformation and structured analytical preparation |
| Gold | Domain-specific analytical tables and aggregated indicators |

### Unity Catalog

Unity Catalog provides a centralised structure for organising
and governing the analytical data assets.

![Unity Catalog](assets/screenshots/databricks/03_unity_catalog.png)

### Gold Analytical Tables

The analytical layer includes seven domain-specific tables:

| Table | Purpose |
|---|---|
| assessment_overview | Global assessment indicators |
| question_performance | Question difficulty and performance |
| error_category_distribution | Newman error prevalence |
| question_error_profile | Question-specific error distributions |
| error_cooccurrence | Joint occurrence of error categories |
| student_performance | Fictional student performance profiles |
| diagnostic_details | Illustrative mathematical diagnostic cases |

## 3. SQL Analytics and Data Engineering

Databricks SQL is used to retrieve, aggregate and analyse
structured assessment data.

The analytical workflow supports question-level performance,
error distributions, error co-occurrence and student
performance profiling.

### SQL Queries

![Databricks SQL Queries](assets/screenshots/databricks/01_sql_queries.png)

### Query Execution History

![Query Execution History](assets/screenshots/databricks/04_query_history.png)

## 4. Interactive Learning Analytics

The Streamlit application retrieves analytical indicators
from Databricks through the Databricks SQL Connector for Python.

### Assessment Overview

![Assessment Overview](assets/screenshots/application/01_assessment_overview.png)

### Question Performance and Newman Error Analysis

![Learning Analytics](assets/screenshots/application/02_learning_analytics.png)

### Analytical Data Explorer

![Data Explorer](assets/screenshots/application/03_data_explorer.png)

The application provides interactive access to assessment
indicators, question-level performance and multi-label
mathematical error distributions.

## 5. AI-Powered Conversational Analytics

The conversational analytics component integrates Databricks
Genie with a custom Streamlit interface through the
Databricks Python SDK.

The assistant is designed to support:

- Natural language data exploration
- Text-to-SQL analytical queries
- Contextual multi-turn conversations
- Question-level performance analysis
- Mathematical error exploration
- Structured analytical results
- Illustrative diagnostic explanations

### Databricks Genie Agent

![Databricks Genie Agent](assets/screenshots/databricks/02_genie_agent.png)

### Conversational AI Application

![AI Assistant](assets/screenshots/application/04_ai_assistant.png)

The assistant operates on the governed analytical layer.
AI-generated interpretations require critical review and
should not be treated as definitive evidence of student reasoning.

## 6. Automated Data Quality Validation

The Synthetic Data Lab implements ten automated structural
validation checks covering:

- Missing values
- Unique response identifiers
- Valid grade ranges
- Valid scoring increments
- Binary error indicators
- Duplicate student-question pairs
- Full-credit consistency
- Below-full-credit consistency
- Complete question coverage
- Artificial data provenance

![Automated Data Validation](assets/screenshots/application/06_data_quality.png)

All ten structural checks passed for the original demonstration
dataset.

Structural validity does not establish empirical
representativeness or pedagogical validity.

## 7. Interactive Synthetic Data Laboratory

The application provides an interactive environment for
generating new independently simulated datasets.

Users can configure the number of fictional students and
random seed, explore statistical distributions, validate
the generated data and export the results.

### Dataset Export

![Dataset Export](assets/screenshots/application/07_dataset_export.png)

Supported export formats:

- CSV
- Apache Parquet
- JSON metadata

Newly generated datasets remain local to the application
session and do not overwrite the Databricks analytical tables.

## 8. Data Governance and Responsible AI

The project follows a privacy-conscious research and
development approach.

Key principles include:

- Separation of confidential research and demonstration data
- Explicit data provenance
- Independent probabilistic simulation
- Governed analytical access
- Reproducible data generation
- Transparent analytical definitions
- Critical review of AI-generated interpretations
- Separation of statistical evidence and pedagogical inference

Institutional assessment records, research-derived synthetic
datasets and unpublished scientific results are excluded
from this demonstration repository.

See [Data Provenance and Governance](docs/data_provenance.md)
for further information.

## 9. Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, SQL |
| Data Processing | pandas, NumPy, PyArrow |
| Cloud Data Platform | Databricks |
| Data Storage | Delta Lake, Apache Parquet |
| Data Governance | Unity Catalog |
| Conversational AI | Databricks Genie |
| Integration | Databricks Python SDK, Databricks SQL Connector |
| Application | Streamlit |
| Visualisation | Plotly |
| Version Control | Git, GitHub |

## 10. Repository Structure

```text
stack-conversational-learning-analytics/
├── assets/
│   ├── screenshots/
│   │   ├── databricks/
│   │   └── application/
│   └── videos/
├── data/
│   └── synthetic/
│       └── demo/
├── databricks_app/
│   ├── app.py
│   ├── pages/
│   ├── services/
│   ├── assets/
│   ├── tests/
│   └── requirements.txt
├── docs/
│   └── data_provenance.md
├── src/
│   ├── generate_demo_dataset.py
│   └── generate_demo_diagnostics.py
├── requirements.txt
└── README.md
```

## 11. Installation and Local Execution

Clone the repository:

```bash
git clone https://github.com/Pen20/stack-conversational-learning-analytics.git

cd stack-conversational-learning-analytics
```

Create a Python environment:

```bash
conda create -n stacklakehouse python=3.12 -y
conda activate stacklakehouse
```

Install the application dependencies:

```bash
pip install -r databricks_app/requirements.txt
```

### Databricks Configuration

A Databricks workspace, SQL warehouse, compatible Gold
analytical tables and configured Genie space are required
for the connected analytics and conversational features.

Create a local `.env` file inside `databricks_app/`:

```env
DATABRICKS_HOST=https://your-workspace.cloud.databricks.com
DATABRICKS_CONFIG_PROFILE=your-profile
DATABRICKS_WAREHOUSE_ID=your-warehouse-id
DATABRICKS_GENIE_SPACE_ID=your-genie-space-id
DATABRICKS_CATALOG=stack_research
DATABRICKS_SCHEMA=gold
```

Authenticate using the Databricks CLI:

```bash
databricks auth login --profile your-profile
```

Start the application:

```bash
cd databricks_app

python -m streamlit run app.py --server.port 8502
```

Open:

```text
http://localhost:8502
```

Never commit credentials or local environment files.

## 12. Project Status and Future Directions

The current implementation is a functional research and
engineering prototype with local Streamlit execution and
Databricks integration.

Future development includes:

- Cloud application deployment
- Extended Lakehouse exploration
- Enhanced governance and monitoring
- Conversational AI reliability assessment
- Automated analytical testing
- Further research into privacy-preserving synthetic data

The project is under active development.

## 13. Author

**Motognon Wastalas d'Assise Dogbalou**

Doctoral Researcher in Applied Data Science and Artificial Intelligence

University of Trieste, Italy

Research and professional interests:

Data Science | Artificial Intelligence | Machine Learning |
Data Engineering | MLOps | Mathematical Modelling |
Conversational Analytics

[GitHub Profile](https://github.com/Pen20)

---

Developed as a research-oriented engineering project
demonstrating the integration of Data Science, modern
data architectures and conversational intelligence.
