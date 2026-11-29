## Muhammad Fawad

**Senior Cloud & AI Engineer** · Brooklyn, NY · 11+ years in DevOps, MLOps, cloud and SRE for banking and payments

I build the platforms that get ML models and LLM applications into production in regulated
environments: governed release paths for data science teams, LLM serving on GPU Kubernetes,
RAG and AI agents with guardrails, and the Terraform, CI/CD and SRE work underneath. I have
done it on GCP, AWS, Azure and on-premises, under SOX, GLBA, FFIEC, SOC 2 and PCI DSS controls.

[Website](https://muhfawad1.github.io) · [LinkedIn](https://www.linkedin.com/in/muhfawad1)

### Results from production work

| Result | What it took |
|---|---|
| **Weeks → days** | Model release cycles for 10+ ML teams, through one governed path to production |
| **~$2M a year** | Cloud spend saved (35%) through FinOps and GPU right-sizing |
| **45% lower** | LLM cost per request: self-hosted vLLM, with simple requests routed to smaller models |
| **30% lower** | Inference latency with vLLM, KServe and Triton |
| **40% lower MTTR** | SLOs, error budgets and 50+ incident runbooks |
| **99.99%** | Uptime for 176 applications across cloud and on-premises |
| **500+ users** | Banking operations staff using a GenAI knowledge assistant I delivered |

### Open source

My production work lives in private employer and client repositories. These public projects
rebuild the same patterns in the open.

**[mlops-platform](https://github.com/MuhFawad1/mlops-platform)**: a production-shaped MLOps
platform for a regulated use case. Continuous training, a champion/challenger quality gate,
human-approved promotion with an audit trail, and drift monitoring that triggers retraining.
One set of manifests deploys to EKS, AKS and GKE.

**[agent-eval-harness](https://github.com/MuhFawad1/agent-eval-harness)**: regression tests for
AI agents, run as a reusable GitHub Action. YAML scenarios assert which tools an agent must and
must not call, with approval-before-payment, prompt-injection and card-data checks and
LLM-as-judge rubrics. In CI the reference agent passes 9/9 scenarios, and a deliberately unsafe
agent is blocked on 7/9, including all four critical safety checks. Works with Claude (API,
Bedrock, Vertex AI) and Azure OpenAI or any OpenAI-compatible endpoint.

### What I work with

- **ML & LLM platforms:** Kubeflow · MLflow · vLLM · KServe · Triton · Ray · FastAPI
- **GenAI & AI agents:** RAG · MCP servers · LangChain · tool allowlists and human approval
- **LLMOps:** Langfuse · LangSmith · LLM evals in CI · guardrails · prompt-injection testing
- **Platform:** Kubernetes · Helm · Istio · Terraform · Argo CD · GitHub Actions · Harness
- **Clouds:** GCP · AWS · Azure · on-premises and hybrid
- **Observability & SRE:** OpenTelemetry · Prometheus · Grafana · ELK stack · Dynatrace · Datadog
- **Data:** Databricks · Spark · Kafka · dbt
- **Languages:** Python · Go · SQL · Bash

**Certifications** (12 active · architect level on AWS, Google Cloud and Azure)

- **AWS:** Solutions Architect – Professional · DevOps Engineer – Professional
- **Google Cloud:** Professional Cloud Architect · Professional Cloud Security Engineer · Professional Cloud Network Engineer
- **Microsoft Azure:** Solutions Architect Expert (AZ-305) · DevOps Engineer Expert (AZ-400) · AI Engineer Associate (AI-102) · Network Engineer Associate (AZ-700) · Administrator Associate (AZ-104)
- **Kubernetes & IaC:** CKA · HashiCorp Terraform Associate
