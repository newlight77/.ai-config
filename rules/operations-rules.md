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
