# Ops Lab

Hands-on lab focused on **Junior Ops / DevOps** workflows: container builds, CI/CD pipelines, Infrastructure as Code (IaC), declarative GitOps deployments, and operational runbooks for product support and on-call response.

## Stack
- **Application:** Lightweight Python HTTP service (`/health` and `/ready` endpoints for operational and probe checks)
- **Containers:** Docker (non-root user, port `8080`)
- **CI/CD:** GitLab CI (`.gitlab-ci.yml`)
- **IaC:** Terraform (AWS) — lab module in `terraform/aws-lab` (VPC, S3, IAM, EC2), locally validated
- **Kubernetes & GitOps:** Helm chart (`charts/payment-service`) + ArgoCD application manifest (`gitops/argocd-app.yaml`)
- **Operations & On-call:** Runbooks under `docs/runbooks/` — planned, see roadmap

## How to run

Run the unit tests:

```bash
python -m unittest discover -s app -p "test_*.py" -v
```

Build and run the container:

```bash
docker build -t ops-lab ./app
docker run -p 8080:8080 ops-lab
```

Then check the probe endpoints:

```bash
curl http://localhost:8080/health
curl http://localhost:8080/ready
```

## Implementation Roadmap
- [x] **Phase 1:** Base service, unit tests, `Dockerfile`, and `.gitlab-ci.yml`
- [x] **Phase 2:** Helm chart and ArgoCD application manifest
- [x] **Phase 3:** AWS infrastructure foundation with Terraform (`terraform/aws-lab`, locally validated; not deployed)
- [ ] **Phase 4:** On-call runbooks and incident troubleshooting notes
