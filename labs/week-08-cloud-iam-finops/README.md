# TP8 - Local cloud: S3, IAM and cost (LocalStack)

## Reproduce
Requires Docker, Terraform and AWS CLI v2. No AWS account needed.
LocalStack is pinned to 4.14.0 because "latest" now requires an auth token.
It gets no security updates: local lab use only.

    docker run -d --name localstack -p 127.0.0.1:4566:4566 localstack/localstack:4.14.0
    $env:AWS_ACCESS_KEY_ID="test"; $env:AWS_SECRET_ACCESS_KEY="test"; $env:AWS_DEFAULT_REGION="us-east-1"
    terraform -chdir=infra-aws init
    terraform -chdir=infra-aws plan -out=tfplan
    terraform -chdir=infra-aws apply tfplan
    terraform -chdir=infra-aws destroy
    docker rm -f localstack

Evidence: plan.txt, verify.txt, destroy.txt.

## IAM least-privilege checklist
1. [OK] Only one action allowed: s3:GetObject.
2. [OK] Resource limited to capstone-models/models/*.
3. [OK] No wildcard action and no Resource "*".
4. [OK] No access keys in the code (dummy "test" values for LocalStack).
5. [OK] Mandatory tags: Project, Environment, Owner, CostCenter.
6. [TODO] Attach the policy to a role, not to a user.
7. [TODO] Use temporary credentials in real AWS.
8. [TODO] Require MFA for human access.
9. [TODO] Block S3 public access explicitly.
10. [TODO] Test denied requests on real AWS (not enforced by LocalStack Community here).

## Cost estimate (AWS Pricing Calculator, Europe (Paris), 2026-12-24)
Assumptions: 730 h/month, On-Demand, S3 5 GB, 1,000 PUT, 10,000 GET,
10 GB internet egress, no taxes or free tier.

| Architecture | Content | USD/month | USD/year |
|---|---|---|---|
| A | 1 t3.small (20 GB gp3), 1 public IPv4, S3 | 23.76 | 285.12 |
| B | 2 Fargate tasks, RDS db.t4g.micro, ALB, 4 public IPv4, S3 | 72.43 | 869.16 |

B costs 48.67 USD more per month (about 3 times A). Main costs: Fargate 21.61,
ALB 19.40, RDS 15.80, IPv4 14.60.
A is cheaper but is a single point of failure, with manual database backups.
B adds managed services and two API tasks, but RDS stays Single-AZ.
Choice for this lab: A.

## Target design (B)
Network: VPC, ALB and tasks in public subnets (no NAT), database private,
security groups allowing only ALB to API and API to database.
Compute: Fargate. Storage: RDS for data, S3 for models.

## Cloud equivalents
| Need | AWS | GCP | Azure |
|---|---|---|---|
| Object storage | S3 | Cloud Storage | Blob Storage |
| Access control | IAM | Cloud IAM | Azure RBAC + Entra ID |
| VM | EC2 | Compute Engine | Virtual Machines |
| Containers | Fargate | Cloud Run | Container Apps |
| PostgreSQL | RDS | Cloud SQL | Azure Database for PostgreSQL |
| Load balancer | ALB | Cloud Load Balancing | Application Gateway |
| Network | VPC | VPC | Virtual Network |

References:
- https://cloud.google.com/docs/get-started/aws-azure-gcp-service-comparison
- https://learn.microsoft.com/azure/architecture/aws-professional/
