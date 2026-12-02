# Ops Lab

Hands-on lab focused on **Junior Ops / DevOps** workflows: container builds, CI/CD pipelines, Infrastructure as Code (IaC), declarative GitOps deployments, and operational runbooks for product support and on-call response.

## Planned Stack
- **Application:** Lightweight HTTP service (`/health` and `/ready` endpoints for operational and probe checks)
- **Containers:** Docker (non-root user, port `8080`)
- **CI/CD:** GitLab CI (`.gitlab-ci.yml`)
- **IaC:** Terraform (AWS)
- **Kubernetes & GitOps:** Helm + ArgoCD
- **Operations & On-call:** Runbooks under `docs/runbooks/`

## Implementation Roadmap
- [ ] **Phase 1:** Base service, unit tests, `Dockerfile`, and `.gitlab-ci.yml`
- [ ] **Phase 2:** Helm chart and ArgoCD application manifest
- [ ] **Phase 3:** AWS infrastructure foundation with Terraform
- [ ] **Phase 4:** On-call runbooks and incident troubleshooting notes