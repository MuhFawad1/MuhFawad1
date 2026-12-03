# 👋 Hi, I'm Muhammad Fawad

<p align="center">
  <img src="banner.svg" alt="Muhammad Fawad: Senior Cloud & AI Engineer. MLOps, LLMOps, AI agents, platform engineering, FinOps, SRE, Kubernetes, Terraform, GCP, AWS, Azure" width="100%" />
</p>

<p align="center">
  <a href="https://fawad.cloud"><img src="assets/btn-website.svg" alt="Website: fawad.cloud" height="54" /></a>&nbsp;
  <a href="https://www.linkedin.com/in/muhfawad1"><img src="assets/btn-linkedin.svg" alt="LinkedIn: in/muhfawad1" height="54" /></a>&nbsp;
  <a href="mailto:muhfawad17@gmail.com"><img src="assets/btn-email.svg" alt="Email: muhfawad17@gmail.com" height="54" /></a>
</p>

## 🚀 I build cloud and AI platforms that are reliable, secure and cost-efficient

**11+ years** in DevOps, MLOps, platform engineering and SRE across **GCP, AWS, Azure and
on-premises**. I take ML models and AI agents to production: governed release paths for data
science teams, LLM serving on GPU Kubernetes, and RAG and AI agents with guardrails. I treat
**cloud cost as an engineering metric**, so FinOps, GPU right-sizing and model routing are part
of the design, not an afterthought. Most recently I've done this in banking and payments, where
every release has to pass **SOX, GLBA, FFIEC, SOC 2 and PCI DSS** controls. I've also been
technical lead for an MLOps group and mentored engineers along the way.

Most of my professional work since 2013 lives in private enterprise repositories. The projects
below are public reference implementations of the platforms I build at work.

> **Focus:** AI agents & MCP · LLMOps & evals · LLM serving (vLLM, KServe, Triton) · MLOps platforms · Platform engineering · FinOps & GPU cost · SRE & SLOs · DevSecOps · multi-cloud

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
      <h3>🏗️ Platform engineering & SRE</h3>
      <ul>
        <li>A platform for 176 applications across cloud and on-premises, running at 99.99% uptime.</li>
        <li>Terraform landing zones and reusable modules that cut new-environment setup time by 50%.</li>
        <li>SLOs, error budgets and 50+ runbooks (MTTR down 40%), and zero-downtime migration of 50+ services to Kubernetes.</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>💰 FinOps & GPU cost</h3>
      <ul>
        <li>About $2M a year (35%) cut from cloud spend through FinOps programs and GPU right-sizing.</li>
        <li>Spot capacity and scale-to-zero schedules for GPU training, cutting training spend by 40%.</li>
        <li>Model routing and per-team token budgets that cut LLM cost per request by 45%.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🛡️ DevSecOps & supply chain</h3>
      <ul>
        <li>Security gates in every pipeline that block 95%+ of high-severity vulnerabilities before production.</li>
        <li>Signed images, SBOMs and policy-as-code admission (OPA/Gatekeeper), with GitOps delivery through Argo CD.</li>
        <li>Model documentation that model-risk reviewers sign off on before release.</li>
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
[![PyPI](https://img.shields.io/pypi/v/agent-eval-gate)](https://pypi.org/project/agent-eval-gate/)

**Regression tests for AI agents**, run as a reusable GitHub Action. YAML scenarios assert
which tools an agent must and must not call, with approval-before-payment, prompt-injection and
card-data checks and LLM-as-judge rubrics. In CI the reference agent passes **9/9** scenarios,
and a deliberately unsafe agent is blocked on **7/9**, including all four critical safety checks.
Works with Claude (API, Bedrock, Vertex AI) and Azure OpenAI or any OpenAI-compatible endpoint.

### [🔀 llm-gateway](https://github.com/MuhFawad1/llm-gateway)
[![CI](https://github.com/MuhFawad1/llm-gateway/actions/workflows/ci.yml/badge.svg)](https://github.com/MuhFawad1/llm-gateway/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/MuhFawad1/llm-gateway)](https://github.com/MuhFawad1/llm-gateway/releases)
[![Artifact Hub](https://img.shields.io/badge/Artifact%20Hub-llm--gateway-2D4857?labelColor=417598&logo=artifacthub&logoColor=white)](https://artifacthub.io/packages/helm/helm-charts1/llm-gateway)

An **OpenAI-compatible LLM gateway in Go**. One endpoint in front of Claude (Claude API, Bedrock,
Vertex AI), Azure OpenAI and vLLM, with **cross-cloud fallback**, circuit breakers, per-team rate
limits and **token budgets**, **PII redaction** before prompts leave the network, and Prometheus
cost metrics. One Helm chart deploys it to **EKS, AKS or GKE**. CI starts the signed image and
checks that fallback works, and govulncheck gates every build.

### [📟 monitoring-observability-stack](https://github.com/MuhFawad1/monitoring-observability-stack)
[![CI](https://github.com/MuhFawad1/monitoring-observability-stack/actions/workflows/ci.yml/badge.svg)](https://github.com/MuhFawad1/monitoring-observability-stack/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/slo-toolkit)](https://pypi.org/project/slo-toolkit/)

**SLOs as code.** YAML specs generate Prometheus recording rules, error-budget metrics,
**multi-window, multi-burn-rate alerts** (page and ticket) and Grafana dashboards. The alerts
are **unit-tested with promtool**, and CI runs them live against the llm-gateway image. Example
SLOs cover llm-gateway and the mlops-platform scoring API, using their real metrics.

### [🚢 gitops-argocd-fleet](https://github.com/MuhFawad1/gitops-argocd-fleet)
[![CI](https://github.com/MuhFawad1/gitops-argocd-fleet/actions/workflows/ci.yml/badge.svg)](https://github.com/MuhFawad1/gitops-argocd-fleet/actions/workflows/ci.yml)
[![End-to-end](https://github.com/MuhFawad1/gitops-argocd-fleet/actions/workflows/e2e.yml/badge.svg)](https://github.com/MuhFawad1/gitops-argocd-fleet/actions/workflows/e2e.yml)

An **Argo CD fleet for EKS, AKS and GKE**. A cluster joins by registering one labelled Secret;
**label-driven ApplicationSets** install the platform, and cloud differences live only in values
files (EKS Pod Identity, Entra Workload ID, GKE Workload Identity). **Kyverno CEL policies** admit
only images signed by this account's release workflows, and llm-gateway ships by **canary gated
on Prometheus analysis**. CI brings the whole fleet up on kind and checks every app is Synced and
Healthy.

### [🏗️ terraform-multicloud-modules](https://github.com/MuhFawad1/terraform-multicloud-modules)
[![CI](https://github.com/MuhFawad1/terraform-multicloud-modules/actions/workflows/ci.yml/badge.svg)](https://github.com/MuhFawad1/terraform-multicloud-modules/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/MuhFawad1/terraform-multicloud-modules)](https://github.com/MuhFawad1/terraform-multicloud-modules/releases)

The **same secure Kubernetes platform on EKS, AKS and GKE** behind one module contract: private
clusters, a **workload identity for each workload**, **keyless GitHub OIDC** for CI, and Argo CD
fleet registration. No static credentials anywhere. CI runs `terraform test` with mocked
providers, tflint and **Trivy**, all without cloud credentials.

### [🧱 databricks-llmops](https://github.com/MuhFawad1/databricks-llmops)
[![CI](https://github.com/MuhFawad1/databricks-llmops/actions/workflows/ci.yml/badge.svg)](https://github.com/MuhFawad1/databricks-llmops/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/MuhFawad1/databricks-llmops)](https://github.com/MuhFawad1/databricks-llmops/releases)

A **reference LLMOps pipeline on Databricks**: a traced support agent (**MLflow 3**) with
guardrails and citations, an **MLflow GenAI evaluation gate** on the exact model that gets
registered, **Unity Catalog** aliases, **AI Gateway** serving and a daily monitor, deployed with
**Asset Bundles**. **Verified end to end on Databricks Free Edition**: the gate passed on
Llama 3.3 70B and tear-down left nothing behind. The golden set is published as a
[Hugging Face dataset](https://huggingface.co/datasets/MuhFawad1/harbor-bank-agent-evals).

### [🔎 multicloud-rag](https://github.com/MuhFawad1/multicloud-rag)
[![CI](https://github.com/MuhFawad1/multicloud-rag/actions/workflows/ci.yml/badge.svg)](https://github.com/MuhFawad1/multicloud-rag/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/MuhFawad1/multicloud-rag)](https://github.com/MuhFawad1/multicloud-rag/releases)

**One RAG service, three clouds**: **Bedrock Knowledge Bases** (S3 Vectors), **Vertex AI RAG
Engine** and **Databricks Vector Search** behind one interface. Generation goes through
llm-gateway, every change is **gated by agent-eval-harness**, and requests carry
**OpenTelemetry GenAI** traces, with Terraform per cloud. Live runs on each cloud are still to come.

### [🧰 mcp-platform-tools](https://github.com/MuhFawad1/mcp-platform-tools)
[![CI](https://github.com/MuhFawad1/mcp-platform-tools/actions/workflows/ci.yml/badge.svg)](https://github.com/MuhFawad1/mcp-platform-tools/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/MuhFawad1/mcp-platform-tools)](https://github.com/MuhFawad1/mcp-platform-tools/releases)

A **governed, read-only MCP server** (TypeScript) that platform teams can hand to AI agents:
deployment and **Argo canary** status, **SLO error budgets** and **LLM spend per team**, behind
**OAuth 2.1** scopes, allowlists, rate limits and an audit log. CI runs it end to end against
llm-gateway, Prometheus and a kind cluster.

### [💳 fraud-scoring-stream](https://github.com/MuhFawad1/fraud-scoring-stream)
[![CI](https://github.com/MuhFawad1/fraud-scoring-stream/actions/workflows/ci.yml/badge.svg)](https://github.com/MuhFawad1/fraud-scoring-stream/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/MuhFawad1/fraud-scoring-stream)](https://github.com/MuhFawad1/fraud-scoring-stream/releases)

**Real-time card fraud scoring in Java**: **Kafka Streams** with exactly-once processing and
per-card 24-hour state, and **ONNX Runtime** scoring in process at about 0.02 ms p99.
**Parity tests** prove the Java service reproduces training's features and scores, and a
failing model sends payments to review, never to approve. The model is trained on synthetic data
and published on [Hugging Face](https://huggingface.co/MuhFawad1/fraud-scoring-model) with its parity fixture.

---

## ⚡ Recent activity

<!--START_SECTION:activity-->
1. 🔀 Opened [MuhFawad1/mcp-platform-tools#9](https://github.com/MuhFawad1/mcp-platform-tools/pull/9): Publish to npm with provenance and list the server in the MCP Registry
2. 🎉 Merged [MuhFawad1/fraud-scoring-stream#10](https://github.com/MuhFawad1/fraud-scoring-stream/pull/10): Link the model on Hugging Face
3. 🎉 Merged [MuhFawad1/llm-gateway#14](https://github.com/MuhFawad1/llm-gateway/pull/14): Fix the Artifact Hub badge link
4. 🎉 Merged [MuhFawad1/fraud-scoring-stream#8](https://github.com/MuhFawad1/fraud-scoring-stream/pull/8): Pin snappy-java to 1.1.10.12 to fix three CVEs from kafka-clients
5. 🎉 Merged [MuhFawad1/llm-gateway#13](https://github.com/MuhFawad1/llm-gateway/pull/13): Artifact Hub: Verified Publisher metadata and badge
6. 🎉 Merged [MuhFawad1/monitoring-observability-stack#9](https://github.com/MuhFawad1/monitoring-observability-stack/pull/9): README: PyPI badge
7. 🎉 Merged [MuhFawad1/agent-eval-harness#13](https://github.com/MuhFawad1/agent-eval-harness/pull/13): README: PyPI badge
8. 🎉 Merged [MuhFawad1/monitoring-observability-stack#8](https://github.com/MuhFawad1/monitoring-observability-stack/pull/8): Publish slo-toolkit to PyPI with trusted publishing
<!--END_SECTION:activity-->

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

**Compliance:** SOX · GLBA · FFIEC · SOC 2 · PCI DSS

### 💻 Languages
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white)
![R](https://img.shields.io/badge/R-276DC3?style=for-the-badge&logo=r&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=postgresql&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)

---

## 🏅 Certifications

**6 verified · architect level on AWS, Google Cloud and Azure**

<sub>Click a badge to verify it on Credly or Microsoft Learn.</sub>

<table>
  <tr>
    <td align="center"><a href="https://www.credly.com/badges/0d91ac94-c2b8-457f-bb00-951dddf39c48/public_url" title="Verify on Credly"><img src="assets/badges/aws-solutions-architect-professional.png" alt="AWS Certified Solutions Architect – Professional" height="88" /></a><br /><sub>AWS SA Pro</sub></td>
    <td align="center"><a href="https://www.credly.com/badges/c5088d11-7f91-416f-9a77-a94f7feeffa0/public_url" title="Verify on Credly"><img src="assets/badges/gcp-professional-cloud-architect.png" alt="Google Cloud Professional Cloud Architect" height="88" /></a><br /><sub>GCP Architect</sub></td>
    <td align="center"><a href="https://www.credly.com/badges/b9aacf79-9525-4599-8b1b-55effc5eaeec/public_url" title="Verify on Credly"><img src="assets/badges/gcp-professional-cloud-network-engineer.png" alt="Google Cloud Professional Cloud Network Engineer" height="88" /></a><br /><sub>GCP Network</sub></td>
    <td align="center"><a href="https://learn.microsoft.com/api/credentials/share/en-us/MuhammadFawad-8820/88EB706E72C6B9DD?sharingId=39D72CE8F826B699" title="Verify on Microsoft Learn"><img src="assets/badges/microsoft-certified-expert.svg" alt="Microsoft Certified: Azure Solutions Architect Expert (AZ-305)" height="88" /></a><br /><sub>AZ-305 Expert</sub></td>
    <td align="center"><a href="https://learn.microsoft.com/api/credentials/share/en-us/MuhammadFawad-8820/1A114CC9CFEA5527?sharingId=39D72CE8F826B699" title="Verify on Microsoft Learn"><img src="assets/badges/microsoft-certified-expert.svg" alt="Microsoft Certified: DevOps Engineer Expert (AZ-400)" height="88" /></a><br /><sub>AZ-400 Expert</sub></td>
    <td align="center"><a href="https://learn.microsoft.com/api/credentials/share/en-us/MuhammadFawad-8820/B4F9250313E170AB?sharingId=39D72CE8F826B699" title="Verify on Microsoft Learn"><img src="assets/badges/microsoft-certified-associate.svg" alt="Microsoft Certified: Azure Administrator Associate (AZ-104)" height="88" /></a><br /><sub>AZ-104 Associate</sub></td>
  </tr>
</table>

![AWS Solutions Architect Professional](https://img.shields.io/badge/AWS-Solutions%20Architect%20Professional-FF9900?style=flat-square&logo=amazonwebservices&logoColor=white)

![GCP Professional Cloud Architect](https://img.shields.io/badge/Google%20Cloud-Professional%20Cloud%20Architect-4285F4?style=flat-square&logo=googlecloud&logoColor=white)
![GCP Professional Cloud Network Engineer](https://img.shields.io/badge/Google%20Cloud-Professional%20Cloud%20Network%20Engineer-4285F4?style=flat-square&logo=googlecloud&logoColor=white)

[![AZ-305](https://img.shields.io/badge/Azure-Solutions%20Architect%20Expert%20(AZ--305)-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)](https://learn.microsoft.com/api/credentials/share/en-us/MuhammadFawad-8820/88EB706E72C6B9DD?sharingId=39D72CE8F826B699)
[![AZ-400](https://img.shields.io/badge/Azure-DevOps%20Engineer%20Expert%20(AZ--400)-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)](https://learn.microsoft.com/api/credentials/share/en-us/MuhammadFawad-8820/1A114CC9CFEA5527?sharingId=39D72CE8F826B699)
[![AZ-104](https://img.shields.io/badge/Azure-Administrator%20Associate%20(AZ--104)-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)](https://learn.microsoft.com/api/credentials/share/en-us/MuhammadFawad-8820/B4F9250313E170AB?sharingId=39D72CE8F826B699)

---

## 🤝 Connect

Happy to talk about platform engineering, MLOps and AI infrastructure. The quickest way to reach me is [LinkedIn](https://www.linkedin.com/in/muhfawad1) or
[email](mailto:muhfawad17@gmail.com). More about my work at
[fawad.cloud](https://fawad.cloud), and my eval datasets are on
[Hugging Face](https://huggingface.co/MuhFawad1).
