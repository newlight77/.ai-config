# Operations Rules

**Mandatory** for every repository of the workspace (generic rule 26). Read the section of the area you change; the skill named in it says how.

## Cluster access

Skill: [`kubernetes-cluster.md`](../skills/kubernetes-cluster.md).

1. **Access is SSH by key only** (password authentication is deactivated). Read the control-node address from the gitignored Ansible inventory (`inventories/<env>/hosts.yaml`); never hardcode an address in prose, scripts or skills.
2. **Cluster access must run outside the sandbox.** In the Shell tool set `required_permissions: ["all"]` for `ssh`, `scp`, `docker`, `gpg`, `kubeseal` or anything that talks to the nodes. Do not retry sandboxed SSH hoping it works.
3. Use non-interactive SSH: `-o BatchMode=yes` (agent terminals cannot answer prompts; a missing key then fails fast). Nodes may be dual-stack; `-4` / `-6` both work.
4. On the control node use `sudo k3s kubectl …` unless a local kubeconfig is explicitly configured.
5. Stay **read-only** (`get`, `describe`, `logs`) until the change and the rollback path are clear.
6. Never commit or paste plaintext secrets. Git holds SealedSecret ciphertext only.

## Cluster safety

Skill: [`kubernetes-cluster.md`](../skills/kubernetes-cluster.md).

- No password SSH; no sandboxed Shell for cluster access.
- No `kubectl delete` / `drain` / blanket `edit` without a plan, preferably backed by a git change.
- No second ingress controller: k3s already ships Traefik in `kube-system`.
- No plaintext `.env` in the config repository.
- No lasting drift that only exists as a live edit.

## Infrastructure as code

**Rule 22.** **Infrastructure and cluster as code**: The infrastructure and the cluster must be rebuildable from the repositories alone, so the whole stack can be recreated and redeployed quickly (for example when changing provider). Every change to a server or to the cluster is made in code first and committed: node setup in the configuration-management repository (playbooks and variables, with the real inventory derived from an example), everything that runs in the cluster in the GitOps repository (applications, chart values, resources, sealed secrets) and the Helm charts. A GitOps controller with `selfHeal` reverts a live `kubectl` edit; change git, not the cluster. A manual change is allowed only as an emergency or a one-off and must be reproduced in code in the same session, with the playbook made idempotent. Never leave a setting that exists only on a machine; prefer provider-agnostic code and keep the rebuild runbook current. See `.ai-config/skills/kubernetes-cluster.md`; the concrete layout is in `shipdeck/.ai-config/rules/shipdeck-rules.md` (rule 5) and `shipdeck-infra-skills.md`.
