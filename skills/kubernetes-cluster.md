# Kubernetes Cluster Skills (k3s, GitOps)

**When to use:** Any SSH, `kubectl`, secret sealing, Helm, Argo CD sync, Ansible node setup or rollout against a k3s / Kubernetes cluster. Read this skill **before** running cluster commands. The concrete cluster (provider, nodes, namespaces, repositories) is described by the project or platform skill, for Shipdeck `shipdeck-infra-skills.md`.

## Principle: rebuildable from the repositories

**Rules (mandatory):** [`rules/operations-rules.md`](../rules/operations-rules.md), rule 22.

## Hard requirements (agent)

**Rules (mandatory):** [`rules/operations-rules.md`](../rules/operations-rules.md).

## Connect and inspect

```bash
ssh -o BatchMode=yes <operator>@<control-node> 'hostname; uptime'
ssh -o BatchMode=yes <operator>@<control-node> '
  sudo k3s kubectl get nodes -o wide
  sudo k3s kubectl -n <namespace> get deploy,po,svc
  sudo k3s kubectl -n <namespace> logs deploy/<app> --tail=80
'
```

Probe public health endpoints from the laptop (`curl -4sfS` / `curl -6sfS https://<host>/health`) before and after a change.

## How to apply changes (GitOps)

| Change type | Where | How it reaches the cluster |
|-------------|-------|----------------------------|
| Non-secret ConfigMap / Helm values | config repository, `environments/<ns>/` | commit, push, Argo CD sync |
| Secrets | config repository, `environments/<ns>/secrets/*.sealed.yaml` | seal locally, commit ciphertext, Argo CD |
| Image / app code | app repository CI | build, push, then a pin commit in the config repository (never `kubectl set image`) |
| Node setup | Ansible | run the playbook; keep it idempotent |
| Emergency one-off | control node | apply, then reconcile git in the same session |

Restart consumers after a Secret or ConfigMap env change so pods reload `envFrom`: `sudo k3s kubectl -n <ns> rollout restart deploy/<app>` then `rollout status … --timeout=180s`.

## Helm and Argo CD

- Charts live with the application code; the config repository holds per-environment values and the Argo CD Applications (app-of-apps root plus an AppProject).
- Check charts before they reach an environment: `helm lint`, `helm template` (same Helm version as Argo CD) and `kubeconform -strict` for every Application.
- Argo CD itself has no GitOps path: it must exist before anything can bootstrap. Public exposure of Argo CD, Prometheus and Loki is avoided; use SSH, `kubectl` or a local `port-forward`.

## Sealed Secrets (vault)

The private key stays **only on the cluster**. Fetch the sealing certificate over SSH (the API may be closed publicly):

```bash
ssh -o BatchMode=yes <operator>@<control-node> \
  'sudo k3s kubectl get secret -n kube-system \
    -l sealedsecrets.bitnami.com/sealed-secrets-key=active \
    -o jsonpath="{.items[0].data.tls\.crt}"' | base64 -d > sealed-secrets.pem
```

Seal a local `KEY=VALUE` file with the config repository's seal script. Merge incomplete seals carefully, never wipe live `DATABASE_URL` or signing keys. Keep plaintext `*.env` and the `.pem` gitignored, and keep a key-name inventory (`*.example.env`) beside the ciphertext so the whole vault can be resealed after a rebuild.

## Images / Docker

- Build on the laptop (`linux/amd64`) or on a self-hosted runner, not under load on the control node.
- Docker, SCP and SSH for any such path also require `required_permissions: ["all"]`.
- Where Argo CD manages a namespace, images reach it through a pin commit; direct `ctr import` / `set image` is refused.

## Safety do-nots

**Rules (mandatory):** [`rules/operations-rules.md`](../rules/operations-rules.md).
