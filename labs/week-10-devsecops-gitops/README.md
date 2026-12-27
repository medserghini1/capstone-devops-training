# TP10 - DevSecOps and GitOps

## Pipeline (.github/workflows/security.yml)
gitleaks, image build, Trivy report (HIGH, CRITICAL), CycloneDX SBOM, gate on
fixable CRITICAL. Trivy action pinned by commit SHA (March 2026 compromise).
The SBOM is generated with Trivy instead of syft.

## GitOps
    kubectl create namespace argocd
    kubectl apply -n argocd --server-side --force-conflicts -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
    kubectl apply -f argocd/application.yaml

- Synced: application.png
- Drift (replicas, ConfigMap) restored by self-heal: drift.txt
- Replica change through PR, then git revert: rollback.txt
- A startupProbe was added after liveness restarts during slow startup.

## Vulnerability triage (AI proposed, reviewed by me)
| Finding | Decision | Justification |
|---|---|---|
| Debian image: 53 HIGH, 0 CRITICAL | Change base to Alpine | No fixed versions shown in the report |
| util-linux CVEs (76642, 78408-78410) | Removed by base change | Affected, no fix in Debian |
| CVE-2026-16742 (systemd-homed) | Not applicable | Only systemd libraries present; systemd-homed does not run in the container |
| Alpine: busybox, ssl_client, sqlite-libs (4 HIGH) | Fixed | apk upgrade |

Results: trivy-before.txt (53) and trivy-after.txt (no HIGH or CRITICAL).
The false positive needs no .trivyignore entry: the package is gone.

## Limitations
- k8s/ still deploys capstone-api:0.4, built on the old Debian image.
- k8s/config.yaml holds a fake Secret; real secrets must not be stored in Git.
- Images are not signed and have no provenance.
- HIGH findings are reported but do not fail the pipeline.
