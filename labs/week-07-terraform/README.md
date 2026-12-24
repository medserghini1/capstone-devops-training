# TP7 - Terraform on the local kind cluster

## Reproduce
Requires Terraform (tested with 1.17.3) and the kind cluster "devops".

    cd infra
    terraform init
    terraform fmt -recursive -check
    terraform validate
    terraform plan -out=tfplan
    terraform apply tfplan
    terraform destroy

## Results
- Plan: 2 to add (plan.txt, taken before the module refactor)
- Apply and idempotence: apply.png
- Module refactor with a moved block: 0 to add, 0 to change, 0 to destroy
- Cleanup: destroy-plan.txt, 2 resources destroyed

## Drift test
LOG_LEVEL was changed to "debug" with kubectl. terraform plan detected it
(drift.txt, drift.png): 1 to change, back to "info". Fixed with terraform apply.

## Remote backend (reading)
    terraform {
      backend "s3" {
        bucket       = "example-tfstate"
        key          = "capstone/terraform.tfstate"
        region       = "eu-west-3"
        encrypt      = true
        use_lockfile = true
      }
    }

A remote backend shares the state within a team and locks it against concurrent
runs. Access must be restricted, because the state can contain secrets.

## AI exercise: security review
AI-generated code, checked with fmt, validate and plan.
- No secrets in the code; the ConfigMap holds only LOG_LEVEL.
- tfstate, tfplan and terraform.tfvars are ignored by Git.
- Provider limited to ~> 2.30, exact version recorded in the lock file.
- Context pinned to kind-devops to avoid targeting another cluster.
- Limitation: local state is unencrypted.
