# AI Engineer Course Plan

## Course overview

| Detail        | Information                                                                 |
| ------------- | --------------------------------------------------------------------------- |
| Course        | AI Engineer                                                                 |
| Instructor    | Tanner Gilligan, Principal AI Engineer at Microsoft                         |
| Dates         | February 9–April 15, 2027                                                   |
| Duration      | 10 weeks                                                                    |
| Meeting times | Tuesdays and Thursdays, 6:00 PM PT / 9:00 PM ET                             |
| Format        | Live online sessions, demonstrations, practical assignments, and a capstone |

The course follows an AI product from problem definition and data preparation
through modeling, LLM/RAG development, deployment, monitoring, and release
readiness. It is intended for software developers, data scientists, and MLOps or
cloud professionals who want to build and operate production AI systems.

## Learning goals

By the end of the course, be prepared to:

- Translate a business need into an ML/AI problem and identify cases where AI
  is not appropriate.
- Assess data quality, provenance, labeling, leakage, representativeness, and
  operational readiness.
- Build meaningful baselines, select evaluation measures, analyze errors, and
  make evidence-based improvements.
- Design LLM applications using prompts, retrieval, memory, and tools, and
  evaluate their quality and risks.
- Package and deploy AI applications with containers and understand core
  Kubernetes and production-release concepts.
- Monitor reliability, cost, data and model quality, drift, and business impact.
- Address privacy, fairness, safety, oversight, and release risks throughout
  the AI lifecycle.

## Chapter-by-chapter schedule

### Week 1 — Problem framing and data sources

#### Chapter 1 — Introduction

**Tuesday, February 9**

- Distinguish AI engineering from ML engineering and data science.
- Decide whether a problem warrants an AI/ML solution.
- Map a business objective to an ML problem type.
- Start the capstone and prepare the development environment.

#### Chapter 2 — Data

**Thursday, February 11**

- Define data contracts and source requirements.
- Find internal or public data and document permissions and provenance.
- Plan sampling and targeted data acquisition.
- Compare human, paid, semi-supervised, and LLM-assisted labeling.
- Consider synthetic-data realism and safety.

### Week 2 — Understanding and preparing data

#### Chapter 3 — Understanding Data

**Tuesday, February 16**

- Establish dataset context, row meaning, and initial label reliability.
- Profile data with tools such as `ydata-profiling` or Sweetviz.
- Clean data and keep transformations auditable.
- Inspect associations, distributions, anomalies, representativeness, drift,
  and seasonality.
- Decide whether the data is ready for the intended task.

#### Chapter 4 — Using Data

**Thursday, February 18**

- Choose train, validation, and test splits suited to time, groups, or classes.
- Address class imbalance with sampling or weighted learning.
- Prevent leakage; handle sensitive fields and version datasets.
- Use cross-validation where data is limited.
- Validate operational data with contracts and record-level checks.

**Assignment 1:** Create and evaluate a task dataset. The listed deadline is one
week after the session.

### Week 3 — Baselines and classification evaluation

#### Chapter 5 — Baseline Modeling

**Tuesday, February 23**

- Establish simple baselines, from random and constant predictions to rules,
  similarity methods, and trained models.
- Explore traditional models such as logistic regression and tree-based
  methods.
- Engineer features for numeric, categorical, text, date/time, and mixed data.
- Consider feature selection, hashing, and dimensionality reduction.
- Match preprocessing and representations to the chosen model family.

#### Chapter 6 — Model Evaluation 1: Classification

**Thursday, February 25**

- Read confusion matrices and define the positive class and error costs.
- Compare accuracy, precision, recall, specificity, F-scores, ROC-AUC, and
  PR-AUC.
- Set thresholds, calibration, and deferral policies based on trade-offs.
- Select primary, secondary, guardrail, and diagnostic measures.
- Compare models across slices, uncertainty, and practical significance.
- Connect offline evaluation with online validation.

**Assignment 2:** Create and evaluate a baseline model. The listed deadline is
one week after the session.

### Week 4 — Broader evaluation and model iteration

#### Chapter 7 — Model Evaluation 2: Beyond Classification

**Tuesday, March 2**

- Evaluate numeric predictions with MAE, RMSE, R², tolerance bands, and
  residual analysis.
- Evaluate ranking and retrieval with measures such as precision/recall at
  _k_, MRR, and NDCG.
- Assess clustering with statistical measures, stability, and human review.
- Evaluate anomaly detection in the context of investigation capacity and alert
  budgets.
- Use time-aware baselines, prediction intervals, and rolling backtests for
  forecasting.

#### Chapter 8 — Model Iteration

**Thursday, March 4**

- Follow a repeatable cycle: baseline, evaluate, diagnose, change, and
  re-evaluate.
- Sample predictions and establish trusted reference labels.
- Investigate failures by data slice, pipeline stage, and model behavior.
- Check that gains are meaningful and do not create unacceptable regressions.
- Explore hyperparameter optimization, overfitting controls, and stopping
  criteria.

**Assignment 3:** Analyze baseline errors and iterate on the model. The listed
deadline is one week after the session.

### Week 5 — LLM fundamentals, evaluation, and fine-tuning

#### Chapter 9 — LLM Fundamentals

**Tuesday, March 9**

- Understand tokens, context windows, attention, and stateless requests.
- Compare models, reasoning capabilities, latency, and cost.
- Configure inference parameters and estimate token costs.
- Practice zero-shot, few-shot, decomposition, and stepwise prompting.
- Handle data boundaries, prompt injection, structured outputs, and validation.

#### Chapter 10 — Evaluation & Fine-Tuning

**Thursday, March 11**

- Define LLM quality criteria, uncertainty behavior, and evaluation sets.
- Compare deterministic checks, rubrics, human review, pairwise evaluation,
  and model-as-judge approaches.
- Diagnose failures and choose whether to improve context, instructions, model,
  or workflow.
- Decide when prompting, RAG, tools, workflow changes, or fine-tuning are
  appropriate.
- Review fine-tuning data, evaluation, trade-offs, and parameter-efficient
  methods such as LoRA and QLoRA.

**Assignment 4:** Develop and iterate on a prompt for an LLM-based task. The
listed deadline is one week after the session.

### Week 6 — RAG, memory, and LLM system building blocks

#### Chapter 11 — RAG & Memory

**Tuesday, March 16**

- Compare direct lookup with vector, keyword, structured, and graph retrieval.
- Trace a RAG pipeline from indexing and query transformation through
  retrieval, reranking, and generation.
- Review vector database options such as Chroma, Pinecone, and pgvector.
- Make decisions about documents, chunking, embeddings, index freshness, and
  source maintenance.
- Evaluate retrieval, grounding, citations, abstention, and end-to-end quality.
- Compare recent-context, summary, structured-profile, and vector-memory
  approaches.

#### Chapter 12 — LLM Systems Building Blocks

**Thursday, March 18**

- Design bounded chains, routes, parallel steps, and draft/review workflows.
- Use function/tool calling with clear schemas and input validation.
- Understand tool integrations such as the Model Context Protocol (MCP).
- Manage summaries, compression, session state, and context budgets.
- Apply guardrails for permissions, prompt injection, PII, and hallucination
  risk.
- Improve reliability with routing, caching, fallbacks, retries, rate limits,
  tracing, and safe failure behavior.
- Evaluate workflows and manage isolation and versioned artifacts.

**Assignment 5:** Build and iterate on a RAG subsystem. The listed deadline is
one week after the session.

### Week 7 — Agentic systems and container orchestration

#### Chapter 13 — Agentic LLM Systems

**Tuesday, March 23**

- Understand agentic loops through tools, state, evidence, and stopping rules.
- Use planning patterns with bounded workflows and task budgets.
- Design for recovery, compounding errors, escalation, and human oversight.
- Set permission, reversibility, and approval boundaries.
- Coordinate multiple agents through shared state and explicit handoffs.
- Evaluate individual components, orchestration, and final outputs.

#### Chapter 14 — Docker & Kubernetes

**Thursday, March 25**

- Compare deployment patterns for traditional ML, hosted LLMs, and agentic
  applications.
- Package model artifacts and serving applications.
- Build production-oriented Docker images with appropriate resources and
  persistent storage.
- Use Docker Compose for multi-service networking, dependencies, and health.
- Learn Kubernetes primitives including Pods, Deployments, Jobs, Services,
  volumes, resource settings, and probes.

**Assignment 6:** Deploy a model and simple UI with Docker. The listed deadline
is one week after the session.

### Week 8 — Production deployment and monitoring

#### Chapter 15 — Production Deployment

**Tuesday, March 30**

- Provision infrastructure and keep staging and production environments
  consistent.
- Coordinate registries, artifacts, compatibility contracts, and release
  manifests.
- Manage runtime configuration, secrets, service identities, RBAC, and least
  privilege.
- Choose application hosting, model serving, and capacity strategies.
- Compare rolling, blue/green, canary, shadow, and rollback releases.
- Use CI/CD gates, readiness checks, audit trails, and separation of duties.

#### Chapter 16 — Monitoring

**Thursday, April 1**

- Monitor infrastructure, application, security, model quality, data, and
  business outcomes.
- Trace latency, throughput, errors, retries, cost, and version context.
- Use delayed labels, proxy signals, and continuous evaluation for feedback.
- Detect data contracts, training-serving skew, and data, feature, label, or
  concept drift.
- Compare drift windows using methods such as PSI, KS tests, and chi-square.
- Turn alerts into diagnosis, improvement candidates, and retraining triggers.

**Assignment 7:** Add monitoring to a Docker deployment and interpret the
results. The listed deadline is one week after the session.

### Week 9 — Responsible AI and engineering practice

#### Chapter 17 — Responsible AI, Fairness, Privacy, and Release Validation

**Tuesday, April 6**

- Analyze AI impacts, affected groups, failure modes, mitigations, and
  residual risk.
- Assess contextual fairness across meaningful slices while protecting
  sensitive information.
- Minimize, control access to, redact, retain, and delete PII across the data
  lifecycle.
- Verify authorization and provenance for confidential, licensed, or
  purpose-limited data.
- Provide oversight, transparency, explanations, correction, and recourse.
- Perform targeted adversarial checks and make evidence-based release
  recommendations.

#### Chapter 18 — AI Engineering in Practice

**Thursday, April 8**

- Explore unfamiliar systems using diagrams, repository evidence, and
  AI-assisted analysis.
- Distinguish experimentation from production engineering and plan uncertain
  work.
- Compare local, containerized, remote, cloud, and GPU development environments.
- Understand role ownership, team context, and different AI engineering work
  modes.
- Assess role fit and prepare evidence-backed resumes, work samples, and
  interviews.

### Week 10 — Peer testing and capstone presentations

#### Chapter 19 — Peer Project Testing

**Tuesday, April 13**

- Test the end-to-end path from data pipeline through model, API, UI, and
  monitoring.
- Conduct peer red-team and load tests.
- Validate error handling and graceful degradation.

**Assignment 8:** Finalize the project before the presentation. The syllabus
lists a one-week deadline; confirm the exact due date because it may fall after
the final class.

#### Chapter 20 — Project Demos

**Thursday, April 15**

- Present a working user interface and the problem it addresses.
- Explain the project's business impact and evaluation evidence.
- Share the source repository and discuss important engineering trade-offs.

## Capstone plan

Build an end-to-end application for a real business problem. Start with a
traditional ML model, then extend the system with RAG and LLM capabilities where
they provide measurable value. The target deliverable is a containerized web
application with evaluation results and a clear business-impact presentation.

Recommended checkpoints:

1. Define the user, business outcome, constraints, risks, and a simple baseline.
2. Source and validate data; record provenance and intended use.
3. Train a baseline and create a repeatable evaluation set.
4. Analyze errors and make targeted improvements.
5. Add retrieval, an LLM, or tools only where justified by the problem.
6. Containerize, test, monitor, and prepare the final demo.

## Ongoing study habits

- Review notes before each session and record key decisions and trade-offs
  afterward.
- Start assignments early and keep datasets, prompts, model versions, and
  evaluation results reproducible.
- Track primary success measures alongside guardrails and failure cases.
- Reserve weekly project time for implementation, evaluation, and documentation.
- Use the capstone to connect each chapter to a working, testable system.
