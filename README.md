# gitops-infra-pipeline

[![Staged Rollout Pipeline](https://github.com/earljohn-spec/gitops-infra-pipeline/actions/workflows/staged-deploy.yml/badge.svg)](https://github.com/earljohn-spec/gitops-infra-pipeline/actions)
![Automated Tests](https://img.shields.io/badge/tests-15%20passed-008060)
![Security Debt](https://img.shields.io/badge/CVE%20Debt-Zero-008060)
![IaC](https://img.shields.io/badge/IaC-Terraform%201.5%2B-5C2D91)

Automated GitOps CI/CD pipeline featuring containerized microservices (`auth-service`, `gateway-service`), modular Infrastructure as Code (Terraform), staged canary traffic shifting (10% -> 100%), automated health probing, and zero-downtime emergency rollbacks.

## Architecture Highlights
- **Staged Rollout Engine:** Dynamic Nginx upstream traffic splitting (`90% Primary` / `10% Canary`).
- **Automated Health Probing:** Probes `/healthz` and latency metrics before promoting to production.
- **Zero-Downtime Rollback:** Automated script reverts traffic split to stable N-1 state upon HTTP failure or >500ms latency spike.
- **AppSec Hardening:** Non-root Docker user (`appuser`), static IaC scanning (Checkov, TFLint), and 100% automated test coverage.

## Repository Governance & Verification
- **Automated Tests:** 15 verified Pytest integration tests covering IaC templates, Docker container security, health check failure thresholds, and rollback triggers.
- **Zero CVE Policy:** Hardened Python 3.11-slim runtime with zero security vulnerabilities.

Architected & Maintained by **Earl John Plaza** (IT Project Manager & Systems Engineer — Davao Del Norte State College of Panabo).