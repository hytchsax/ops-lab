# Terraform AWS Lab

A small, honest **lab project** for learning and showing Terraform patterns that
junior DevOps postings ask for. It is not a production deployment, and it does
not claim any AWS certification.

## What it covers

- **VPC** — VPC, public subnet, internet gateway, route table, and a security
  group that only allows SSH from one operator IP (no public ingress by default).
- **S3** — private bucket with versioning, server-side encryption, and public
  access blocked.
- **IAM** — least-privilege role and instance profile so the EC2 instance can
  list, read, and write only this lab bucket.
- **EC2** — small instance with IMDSv2 required and an encrypted root volume.

## Design choices

- Variables for names, CIDRs, instance type, AMI, and the allowed SSH IP, so
  nothing environment-specific is hardcoded.
- Consistent tags (`Project`, `Environment`, `ManagedBy`, `Scope = lab`).
- Secure defaults first: private bucket, blocked public access, IMDSv2,
  encrypted disk, single-IP SSH.

## Local validation (no AWS account needed)

```bash
terraform fmt -check -recursive
terraform init -backend=false
terraform validate
```

Validation checks syntax and internal consistency only. Nothing here was
deployed to AWS as part of this lab, and no cloud credentials are included.

## If you ever run it for real

You would need your own AWS account, a region-specific AMI ID, a unique bucket
suffix, and your own IP in `allowed_ssh_cidr`. Review costs first — EC2 and
data transfer are not free — and run `terraform destroy` when done.
