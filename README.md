# 👋 Hi, I'm Muhammad Fawad

<p align="center">
  <img src="banner.svg" alt="Muhammad Fawad: Senior Cloud & AI Engineer. MLOps, LLMOps, AI agents, Kubernetes, Terraform, GCP, AWS, Azure" width="100%" />
</p>

<p align="center">
  <a href="https://muhfawad1.github.io"><img src="https://img.shields.io/badge/Website-muhfawad1.github.io-17365d?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Website" /></a>
  <a href="https://www.linkedin.com/in/muhfawad1"><img src="https://img.shields.io/badge/LinkedIn-muhfawad1-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:muhfawad17@gmail.com"><img src="https://img.shields.io/badge/Email-muhfawad17%40gmail.com-1890a8?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
</p>

## 🏦 I take ML models and AI agents to production in banking and payments

**11+ years** in DevOps, MLOps, cloud and SRE across **GCP, AWS, Azure and on-premises**, under
**SOX, GLBA, FFIEC, SOC 2 and PCI DSS** controls. I build governed release paths for data
science teams, LLM serving on GPU Kubernetes, and RAG and AI agents with guardrails, plus the
Terraform, CI/CD and SRE work underneath. I've also been technical lead for an MLOps group and
mentored engineers along the way.

> **Focus:** AI agents & MCP · LLMOps & evals · LLM serving (vLLM, KServe, Triton) · MLOps platforms · Kubernetes · Terraform · multi-cloud

---

## 📈 Results from production work

| Result | What it took |
|---|---|
| ⏱️ **Weeks → days** | Model release cycles for 10+ ML teams, through one governed path to production |
| 💰 **~$2M a year** | Cloud spend saved (35%) through FinOps and GPU right-sizing |
| 📉 **45% lower** | LLM cost per request: self-hosted vLLM, with simple requests routed to smaller models |
| ⚡ **30% lower** | Inference latency with vLLM, KServe and Triton |
| 🚨 **40% lower MTTR** | SLOs, error budgets and 50+ incident runbooks |
| 🟢 **99.99%** | Uptime for 176 applications across cloud and on-premises |
| 👥 **500+ users** | Banking operations staff using a GenAI knowledge assistant I delivered |

---

## 🧠 What I build

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <h3>🤖 AI agents & MCP</h3>
      <ul>
        <li>MCP servers that expose business APIs to agents as governed tools: OAuth scopes, a dedicated identity per tool, input validation and per-call audit logs.</li>
        <li>Tool allowlists and human approval before any payment action.</li>
        <li>Guardrails for PII redaction and prompt-injection testing.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🚀 LLM serving & LLMOps</h3>
      <ul>
        <li>Open-weight models on vLLM, KServe and Triton in GPU node pools, with autoscaling and spot capacity.</li>
        <li>Routing simple requests to smaller models, and tracking token spend per client.</li>
        <li>Every prompt, model and retrieval change gated in CI on golden test sets, with Langfuse and LangSmith tracing.</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🏭 MLOps platforms</h3>
      <ul>
        <li>One governed path to production shared by many data science teams.</li>
        <li>Evaluation gates and SOX approval gates before every promotion.</li>
        <li>Full lineage in MLflow and the model registry, and drift alerts that trigger retraining.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>☁️ Cloud platforms & SRE</h3>
      <ul>
        <li>Terraform landing zones and reusable modules under one security baseline.</li>
        <li>GitOps delivery with Argo CD, signed images and SBOMs.</li>
        <li>Zero-trust policies, SLOs and error budgets, and FinOps.</li>
      </ul>
    </td>
  </tr>
</table>

---

## 🚀 Open-source projects

My production work lives in private employer and client repositories. These public projects
rebuild the same patterns in the open.

### [🏭 mlops-platform](https://github.com/MuhFawad1/mlops-platform)
[![CI](https://github.com/MuhFawad1/mlops-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/MuhFawad1/mlops-platform/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/MuhFawad1/mlops-platform)](https://github.com/MuhFawad1/mlops-platform/releases)

A production-shaped **MLOps platform for a regulated use case**. Continuous training, a
champion/challenger quality gate, human-approved promotion with an audit trail, and drift
monitoring that triggers retraining. One set of manifests deploys to **EKS, AKS and GKE**.

### [🧪 agent-eval-harness](https://github.com/MuhFawad1/agent-eval-harness)
[![CI](https://github.com/MuhFawad1/agent-eval-harness/actions/workflows/ci.yml/badge.svg)](https://github.com/MuhFawad1/agent-eval-harness/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/MuhFawad1/agent-eval-harness)](https://github.com/MuhFawad1/agent-eval-harness/releases)

**Regression tests for AI agents**, run as a reusable GitHub Action. YAML scenarios assert
which tools an agent must and must not call, with approval-before-payment, prompt-injection and
card-data checks and LLM-as-judge rubrics. In CI the reference agent passes **9/9** scenarios,
and a deliberately unsafe agent is blocked on **7/9**, including all four critical safety checks.
Works with Claude (API, Bedrock, Vertex AI) and Azure OpenAI or any OpenAI-compatible endpoint.

### [🔀 llm-gateway](https://github.com/MuhFawad1/llm-gateway)
[![CI](https://github.com/MuhFawad1/llm-gateway/actions/workflows/ci.yml/badge.svg)](https://github.com/MuhFawad1/llm-gateway/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/MuhFawad1/llm-gateway)](https://github.com/MuhFawad1/llm-gateway/releases)

An **OpenAI-compatible LLM gateway in Go**. One endpoint in front of Claude (Claude API, Bedrock,
Vertex AI), Azure OpenAI and vLLM, with **cross-cloud fallback**, circuit breakers, per-team rate
limits and **token budgets**, **PII redaction** before prompts leave the network, and Prometheus
cost metrics. One Helm chart deploys it to **EKS, AKS or GKE**. CI starts the signed image and
checks that fallback works, and govulncheck gates every build.

### [📟 monitoring-observability-stack](https://github.com/MuhFawad1/monitoring-observability-stack)
[![CI](https://github.com/MuhFawad1/monitoring-observability-stack/actions/workflows/ci.yml/badge.svg)](https://github.com/MuhFawad1/monitoring-observability-stack/actions/workflows/ci.yml)

**SLOs as code.** YAML specs generate Prometheus recording rules, error-budget metrics,
**multi-window, multi-burn-rate alerts** (page and ticket) and Grafana dashboards. The alerts
are **unit-tested with promtool**, and CI runs them live against the llm-gateway image. Example
SLOs cover llm-gateway and the mlops-platform scoring API, using their real metrics.

---

## 🧩 Tech stack

### 🤖 AI, ML & LLMOps
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white)
![vLLM](https://img.shields.io/badge/vLLM-30A2FF?style=for-the-badge)
![KServe](https://img.shields.io/badge/KServe-2F6FD8?style=for-the-badge)
![Triton](https://img.shields.io/badge/Triton-76B900?style=for-the-badge&logo=nvidia&logoColor=white)
![MLflow](https://img.shields.io/badge/MLflow-0194E2?style=for-the-badge&logo=mlflow&logoColor=white)
![Kubeflow](https://img.shields.io/badge/Kubeflow-4279F4?style=for-the-badge&logo=kubeflow&logoColor=white)
![Ray](https://img.shields.io/badge/Ray-028CF0?style=for-the-badge&logo=ray&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![LangSmith](https://img.shields.io/badge/LangSmith-1C3C3C?style=for-the-badge)
![Langfuse](https://img.shields.io/badge/Langfuse-0A0A0A?style=for-the-badge)
![MCP](https://img.shields.io/badge/Model%20Context%20Protocol-5A29E4?style=for-the-badge)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Databricks](https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white)

### ☁️ Cloud & infrastructure as code
![Google Cloud](https://img.shields.io/badge/Google%20Cloud-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white)
![Azure](https://img.shields.io/badge/Azure-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-844FBA?style=for-the-badge&logo=terraform&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)

### ☸️ Kubernetes & delivery
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Helm](https://img.shields.io/badge/Helm-0F1689?style=for-the-badge&logo=helm&logoColor=white)
![Istio](https://img.shields.io/badge/Istio-466BB0?style=for-the-badge&logo=istio&logoColor=white)
![Argo CD](https://img.shields.io/badge/Argo%20CD-EF7B4D?style=for-the-badge&logo=argo&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Harness](https://img.shields.io/badge/Harness-00ADE4?style=for-the-badge&logo=harness&logoColor=white)

### 📊 Observability & SRE
![OpenTelemetry](https://img.shields.io/badge/OpenTelemetry-000000?style=for-the-badge&logo=opentelemetry&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white)
![ELK](https://img.shields.io/badge/ELK%20Stack-005571?style=for-the-badge&logo=elastic&logoColor=white)
![Datadog](https://img.shields.io/badge/Datadog-632CA6?style=for-the-badge&logo=datadog&logoColor=white)
![Dynatrace](https://img.shields.io/badge/Dynatrace-1496FF?style=for-the-badge&logo=dynatrace&logoColor=white)

### 🔐 Security & compliance
![OPA](https://img.shields.io/badge/OPA%20Gatekeeper-7D9199?style=for-the-badge&logo=openpolicyagent&logoColor=white)
![Trivy](https://img.shields.io/badge/Trivy-1904DA?style=for-the-badge)
![SonarQube](https://img.shields.io/badge/SonarQube-4E9BCD?style=for-the-badge&logo=sonarqubeserver&logoColor=white)
![SBOM](https://img.shields.io/badge/SBOM%20%26%20signed%20images-2E3440?style=for-the-badge)

**Compliance:** SOX · GLBA · FFIEC · SOC 2 · PCI DSS &nbsp;·&nbsp; **Languages:** Python · Go · SQL · Bash

---

## 🏅 Certifications

**12 active · architect level on AWS, Google Cloud and Azure**

![AWS Solutions Architect Professional](https://img.shields.io/badge/AWS-Solutions%20Architect%20Professional-FF9900?style=flat-square&logo=amazonwebservices&logoColor=white)
![AWS DevOps Engineer Professional](https://img.shields.io/badge/AWS-DevOps%20Engineer%20Professional-FF9900?style=flat-square&logo=amazonwebservices&logoColor=white)

![GCP Professional Cloud Architect](https://img.shields.io/badge/Google%20Cloud-Professional%20Cloud%20Architect-4285F4?style=flat-square&logo=googlecloud&logoColor=white)
![GCP Professional Cloud Security Engineer](https://img.shields.io/badge/Google%20Cloud-Professional%20Cloud%20Security%20Engineer-4285F4?style=flat-square&logo=googlecloud&logoColor=white)
![GCP Professional Cloud Network Engineer](https://img.shields.io/badge/Google%20Cloud-Professional%20Cloud%20Network%20Engineer-4285F4?style=flat-square&logo=googlecloud&logoColor=white)

![AZ-305](https://img.shields.io/badge/Azure-Solutions%20Architect%20Expert%20(AZ--305)-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)
![AZ-400](https://img.shields.io/badge/Azure-DevOps%20Engineer%20Expert%20(AZ--400)-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)
![AI-102](https://img.shields.io/badge/Azure-AI%20Engineer%20Associate%20(AI--102)-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)
![AZ-700](https://img.shields.io/badge/Azure-Network%20Engineer%20Associate%20(AZ--700)-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)
![AZ-104](https://img.shields.io/badge/Azure-Administrator%20Associate%20(AZ--104)-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)

![CKA](https://img.shields.io/badge/CNCF-Certified%20Kubernetes%20Administrator-326CE5?style=flat-square&logo=kubernetes&logoColor=white)
![Terraform Associate](https://img.shields.io/badge/HashiCorp-Terraform%20Associate-844FBA?style=flat-square&logo=terraform&logoColor=white)

---

## 🤝 Connect

Happy to talk about platform engineering, MLOps and AI infrastructure. The quickest way to reach me is [LinkedIn](https://www.linkedin.com/in/muhfawad1) or
[email](mailto:muhfawad17@gmail.com). More about my work at
[muhfawad1.github.io](https://muhfawad1.github.io).
