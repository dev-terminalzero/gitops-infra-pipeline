# Automated GitOps Infrastructure & DevSecOps Pipeline (`gitops-infra-pipeline`)

[![CI Pipeline](https://github.com/dev-terminalzero/gitops-infra-pipeline/actions/workflows/staged-deploy.yml/badge.svg)](https://github.com/dev-terminalzero/gitops-infra-pipeline/actions/workflows/staged-deploy.yml)
[![Tests Passing](https://img.shields.io/badge/Pytest-30%20Passing-emerald?style=flat-square)](https://github.com/dev-terminalzero/gitops-infra-pipeline)

Automated GitOps Infrastructure-as-Code (IaC) deployment pipeline with containerized FastAPI microservices (`auth-service`, `gateway-service`), modular Terraform configurations, Trivy DevSecOps container security scanning, Nginx canary routing (90/10 traffic split), and zero-downtime rollback scripts.

---

## Core Infrastructure Features
- `DevSecOps Gate` — Trivy vulnerability scanning blocking deployments on critical vulnerabilities
- `Nginx Canary Router` — Dynamic traffic routing serving 90% production baseline and 10% canary
- `Terraform IaC` — Modular infrastructure provisioning (`main.tf`, `variables.tf`, `outputs.tf`)
- `Resilience & Health` — Automated health probes and zero-downtime bash rollback scripts (`scripts/rollback.sh`)

---

## Quickstart & Testing

```bash
python -m pytest tests/ -q
```
---

## Governance
- WBS Governance: Formally documented under PMBOK/IEEE standards in docs/WBS.md.
- Role Authority: IT Project Manager (dev-terminalzero)
