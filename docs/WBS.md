# Work Breakdown Structure (WBS)

**Project:** GitOps Infrastructure & Canary Deployment Pipeline (`gitops-infra-pipeline`)  
**IT Project Manager:** Earl John Plaza  
**Institution:** Davao Del Norte State College of Panabo (BSIT 3rd Year)  
**Governance Standard:** PMBOK / IEEE Systems Engineering Standard  

---

## 1.0 gitops-infra-pipeline

### 1.1 Project Governance & Management (PM: Earl John Plaza)
- **1.1.1 Project Charter & Scope Baseline:** Define infrastructure goals, canary shifting objectives, and quality gates.
- **1.1.2 RACI Matrix & Governance Rules:** Map PM (Accountable), Systems Architect, DevOps, AppSec, and SRE roles.
- **1.1.3 Work Breakdown Structure (WBS):** Formally decompose infrastructure deliverables and testing scope.
- **1.1.4 Quality Gate & Release Governance:** Enforce zero-CVE container standards and automated test pass criteria before deployment.

### 1.2 Systems Architecture & Topology (Systems Architect)
- **1.2.1 Microservice Topology:** Spec FastAPI authentication (`auth-service`) and routing (`gateway-service`) nodes.
- **1.2.2 Traffic Routing Strategy:** Design dynamic Nginx upstream canary shift (90% Primary / 10% Canary).
- **1.2.3 Component Reliability:** Establish circuit breaking and zero-downtime rollback requirements.

### 1.3 Infrastructure as Code (IaC) & Microservices (DevOps Lead)
- **1.3.1 Modular Terraform Engine:** Author `main.tf`, `variables.tf`, and `outputs.tf` for container networking.
- **1.3.2 Microservice Containerization:** Build production Dockerfiles using non-root Python 3.11 runtimes.
- **1.3.3 Nginx Canary Configuration:** Configure dynamic weighted proxy routing rules.

### 1.4 DevSecOps & Security Hardening (AppSec Engineer)
- **1.4.1 Static IaC Security Analysis:** Checkov security scanning rules and policy enforcement.
- **1.4.2 Terraform Linting:** TFLint syntax verification and code cleanliness rules.
- **1.4.3 Container Image Scanning:** Trivy scanning integration for zero CRITICAL/HIGH CVE debt.
- **1.4.4 Dockerfile Linting:** Hadolint static analysis for container security best practices.

### 1.5 Quality Assurance & Site Reliability (SRE / QA Lead)
- **1.5.1 Health Probe Automation:** Execute `scripts/health_check.py` for continuous uptime monitoring.
- **1.5.2 Failure Mitigation:** Trigger `scripts/rollback.sh` on probe failure to instantly revert canary shift.
- **1.5.3 Pytest Core Suite:** 15 initial integration tests validating endpoints, IaC syntax, and routing.
- **1.5.4 Pytest Resilience & Chaos Expansion:** 15 additional automated tests validating rate limits, payload injection, latency, and fault recovery.