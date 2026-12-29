# Changelog

All notable changes to this role are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the role uses
[Semantic Versioning](https://semver.org/) as described in the README.

## [Unreleased]

## [3.10.1] - 2026-12-29

### Changed

- Update Argo CD to chart 10.20.14, Headlamp to 0.47.0, kube-prometheus-stack
  to 96.11.1 and Traefik to chart 43.4.0.
- Update ShellCheck to 0.12.0 and the Renovate action to 48.0.4. Keep separate
  Ansible dependencies for Python 3.12 and 3.13 or later.

### Fixed

- Read the second play recap directly in the idempotence check so an early
  grep match cannot hide a change on large clusters under `pipefail`.
- Verify the Headlamp image tag against the configured chart version so
  version updates no longer require a second pin in the template tests.

## [3.10.0] - 2026-12-23

### Changed

- Update cert-manager from 1.21.3 to 1.22.0. Read its
  [upgrade notes](https://cert-manager.io/docs/releases/upgrading/upgrading-1.21-1.22/)
  first: ECDSA certificates without a `size` get P-384 keys at their next renewal, and
  the webhook rejects more invalid certificates. If you roll back, use 1.21.4 or
  later: `kubernetes_cert_manager_version: v1.21.4`.
- Update Longhorn from 1.13.0 to 1.13.1, which fixes data loss in V1 volumes while a
  replica is rebuilt. If you use V2 volumes and come from Longhorn 1.12.0 or 1.12.1,
  detach them before the upgrade. The iSCSI port (TCP 3260) is no longer open to other
  pods and hosts.
- Update kube-prometheus-stack from 96.2.1 to 96.9.1 (Prometheus Operator 0.96),
  Traefik chart from 43.3.0 to 43.3.1, Velero chart from 12.2.5 to 12.2.6 and
  metrics-server from 0.9.1 to 0.9.2.
- Install the Velero chart from its new repository,
  `https://velero-io.github.io/helm-chart`. The project has moved there.

## [3.9.9] - 2026-12-23

### Fixed

- Offline upgrades now work with a new bundle. `examples/upgrade.yml` imports its
  images on every node before the first controller is upgraded, and
  `cilium upgrade` uses the staged chart instead of downloading one. Playbooks of
  your own need the same first play; see [offline installation](docs/offline.md#upgrade-an-offline-cluster).
- `examples/remove-node.yml` stops when the API server does not answer. Before, it
  took the node for unregistered, skipped the drain and the Longhorn eviction, and
  reset it anyway.
- A controller that joins a cluster on an older release than `kubernetes_version`
  pulls the images of the running release; kubeadm refused the newer ones.
- `kubernetes_prometheus_stack_enabled` installs Helm also when nothing else needs it.
- A Grafana admin password may contain commas and backslashes, and no longer
  shows up in the process list during the installation.

## [3.9.8] - 2026-12-19

### Changed

- Update Kubernetes from 1.36.7 to 1.36.8 and Cilium from 1.20.5 to
  1.20.6. Use the rolling upgrade playbook for existing clusters.
- Update the Renovate action to 48.0.3 and the CodeQL SARIF uploader
  to 4.39.7.

## [3.9.7] - 2026-12-16

### Security

- Update the optional Traefik chart from 43.1.0 to 43.3.0. Traefik 3.8.2
  includes the [3.8.1 security fixes](https://github.com/traefik/traefik/releases/tag/v3.8.1).
- Update the Argo CD chart from 10.20.4 to 10.20.12.
  [Argo CD 3.6.6](https://github.com/argoproj/argo-cd/releases/tag/v3.6.6)
  bundles Helm 4.3.3. Charts with external JSON schema references must
  bundle those references locally. The controller host still uses Helm 3.
- Update kube-prometheus-stack from 94.5.0 to 96.2.1 for the Grafana
  chart 15.0.0 fix and the [Prometheus 3.17.0 security updates](https://github.com/prometheus/prometheus/releases/tag/v3.17.0).
  See the [upgrade notes](README.md#observability) before applying.

These add-ons remain opt-in. Rebuild offline bundles for Traefik and
Argo CD before updating offline clusters.

## [3.9.6] - 2026-12-15

### Fixed

- Stage the etcd snapshot and configuration archive together. A failed
  archive no longer leaves a new snapshot with an incomplete recovery file.

## [3.9.5] - 2026-12-15

### Fixed

- Resume interrupted node upgrades without removing a pre-existing cordon.
  Validate each host before upgrading it.

## [3.9.4] - 2026-12-12

### Fixed

- `kubeadm init` and the control-plane `kubeadm join` failed when
  registry.k8s.io answered 429 Too Many Requests, as they pull the images
  without retrying. The role pulls the control-plane images first with
  `kubeadm config images pull`, retried like the other downloads
  (`kubernetes_download_retries`, `kubernetes_download_delay`). Not in offline
  mode, where the images are already loaded.

## [3.9.3] - 2026-12-08

### Changed

- Component updates:
  - Traefik chart 43.0.0 -> 43.1.0. It updates the Traefik Hub CRDs, which
    the role applies before the upgrade (since 3.9.0).
  - kube-prometheus-stack chart 94.4.1 -> 94.5.0.
  - Helm v3.22.1 -> v3.22.2.

## [3.9.2] - 2026-12-03

### Changed

- Component updates:
  - kube-prometheus-stack chart 94.2.2 -> 94.4.1.
  - Argo CD chart 10.20.2 -> 10.20.4.
- CI: renovatebot/github-action 48.0.1 (Renovate 45), ansible-lint 26.11.1,
  ansible-core 2.21.7 on Python 3.12 (2.22.1 needs Python 3.13). The lock file
  `.github/requirements/ci.txt` is generated with
  `uv pip compile --universal --generate-hashes --no-header --no-annotate
  --python-version 3.12`, so it keeps the Python 3.12 entries that Dependabot
  dropped.

## [3.9.1] - 2026-12-03

### Changed

- Kubernetes 1.36.5 -> 1.36.7 (patch releases; Cilium 1.20 supports 1.36).
  Existing clusters move with the rolling upgrade (`examples/upgrade.yml`).

## [3.9.0] - 2026-12-03

### Changed

- Component updates:
  - Traefik chart 42.4.1 -> 43.0.0 (Traefik Proxy v3.8.0). The chart now
    supports only Traefik Proxy v3.7+; with the Gateway API provider, Proxy
    v3.8 needs the Gateway API v1.7.0 CRDs and `TCPRoute` objects on
    `gateway.networking.k8s.io/v1`. Move your `TCPRoute` manifests before you
    upgrade; the CRDs are applied by the role (below).
  - kube-prometheus-stack chart 93.9.0 -> 94.2.2. 94.0.0 stops mounting
    service account tokens into Alertmanager, Thanos Ruler and the admission
    webhook by default and scopes the admission webhook job RBAC; 94.1.0 moves
    to the prometheus-node-exporter 6 subchart.
  - Argo CD chart 10.18.2 -> 10.20.2.
  - velero-plugin-for-aws v1.14.4 -> v1.14.5.
- CI: renovatebot/github-action 46.3.15, sigstore/cosign-installer 4.1.4,
  github/codeql-action/upload-sarif 4.39.5.
- Dependabot skips ossf/scorecard-action 2.6.0, whose published image is
  missing from ghcr.io; the Scorecard workflow stays on v2.5.0.

### Fixed

- Traefik upgrades now update the CRDs that ship in the chart.
  `helm upgrade` never touches a chart's `crds/` directory, so an existing
  cluster kept the CRDs of the first installed chart. The role applies them
  with `kubectl apply --server-side` before the upgrade, online and offline
  (from the staged chart archive).

## [3.8.0] - 2026-11-24

### Added

- `kubernetes_addons_extra_values`: more Helm values per add-on (`traefik`,
  `cert-manager`, `argocd`, `velero`), merged recursively over the role's
  values, for example a registry mirror for an image. Argo CD's Redis comes
  from `ecr-public.aws.com`, which rate-limits anonymous pulls (`429 Too Many
  Requests: Data limit exceeded`) on shared CI runners.

## [3.7.0] - 2026-11-24

### Added

- `LICENSE`: MIT, as `meta/main.yml` already declares.

### Changed

- CI hardening for OpenSSF Scorecard: every GitHub Action is pinned to a
  commit SHA (the SLSA generator stays on its tag, as it requires), CI installs
  ansible-core, ansible-lint and shellcheck-py from the hash-pinned
  `.github/requirements/ci.txt` (kept up to date by Dependabot), and the
  Renovate workflow grants its write permissions to its job instead of to the
  whole workflow.
- Component updates:
  - Argo CD chart 10.18.0 -> 10.18.2.
  - kube-prometheus-stack chart 93.4.0 -> 93.9.0.
- Renovate keeps velero-plugin-for-aws on v1.14.x: v1.15.x is for Velero 1.19,
  but the pinned Velero chart (12.2.x) deploys Velero 1.18.

### Fixed

- The Velero test took the AWS plugin version from a hardcoded string, so
  every plugin update failed CI.

## [3.6.0] - 2026-11-18

### Added

- Signed releases: every new release gets a source archive, `SHA256SUMS`,
  Sigstore signatures (`*.sigstore.json`) and SLSA build provenance
  (`*.intoto.jsonl`), made by the new `sign-release.yml` workflow. How to
  verify them is in the new `SECURITY.md`, which also says how to report a
  vulnerability.
- OpenSSF Scorecard workflow and README badges.

### Changed

- Component updates:
  - Cilium 1.20.4 -> 1.20.5 and the Cilium CLI v0.20.1 -> v0.20.3.
  - metrics-server v0.9.0 -> v0.9.1.
  - Velero chart 12.2.3 -> 12.2.5.
  - Argo CD chart 10.12.1 -> 10.18.0.
  - Traefik chart 42.3.0 -> 42.4.1.
  - kube-prometheus-stack chart 92.14.0 -> 93.4.0, with Prometheus Operator
    v0.95.1. Its CRDs are updated by the chart's upgrade job (below), so no
    manual `kubectl apply` is needed on existing clusters.
- kube-prometheus-stack is installed and upgraded with the chart's CRD upgrade
  job (`crds.upgradeJob.enabled=true`). `helm upgrade` does not update CRDs,
  so upgrading the chart to a new major version left the old CRDs in place.

### Fixed

- Renovate's pull requests got no checks, because GitHub starts no workflows
  for pull requests made with the workflow token. The Renovate workflow now
  starts "CI and release" and "Offline bundle build" on them.
- Renovate warned on every run that it cannot access vulnerability alerts:
  the workflow token cannot read Dependabot alerts, and they would not apply
  to the versions pinned in `defaults/main.yml`. The lookup is now off.
- The Renovate workflow did not start the checks on Renovate's pull requests:
  GitHub creates a `pull_request` run for them that waits for approval, and
  the workflow counted it as a run. Runs waiting for approval no longer count.
- Renovate opened at most 2 pull requests per hour, which with a weekly
  schedule meant 2 per week. The hourly limit is removed (`prHourlyLimit: 0`);
  at most 10 are open at a time.
- The component versions in the README table and in `meta/argument_specs.yml`
  were not updated with `defaults/main.yml`. The new
  `.github/scripts/sync-defaults.sh` copies them; Renovate runs it after each
  update, and CI fails when they differ (`sync-defaults.sh --check`).

## [3.5.0] - 2026-11-08

### Added

- `kubernetes_download_retries` (default 5), `kubernetes_download_delay`
  (15 seconds) and `kubernetes_download_timeout` (60 seconds per try).

### Changed

- Downloads from upstream are retried instead of failing the run on the first
  error: the Cilium CLI, Helm, the metrics-server and Longhorn manifests, the
  Cilium chart of the offline build, the Kubernetes apt key, and the release
  lookups for versions set to `latest`. Their timeout was 10 seconds
  (30 for the lookups). Found when a GitHub outage made the end-to-end tests of
  terraform-kubernetes time out on the Cilium CLI download.

## [3.4.1] - 2026-11-06

### Fixed

- Offline installs: Hubble UI stayed Pending, because the Cilium chart still
  rendered its frontend and backend images with pinned digests, which the
  images imported from the bundle do not match, so containerd tried to pull
  them. `hubble.ui.frontend` and `hubble.ui.backend` now use tag-only
  references in offline mode like the other Cilium images, and the bundle
  build check fails on any digest reference. Found by the offline end-to-end
  test of terraform-kubernetes.

## [3.4.0] - 2026-11-05

### Added

- Build the offline bundle without a cluster: `examples/offline-build.yml`
  (`tasks_from: offline_build`) runs on one Ubuntu host or container with
  internet access and produces the same bundle as the `offline_stage` tag.
  Packages are pinned from the repositories, and the image list is computed
  from kubeadm, containerd, the rendered Cilium and add-on charts and the
  pinned manifests instead of from running pods. It always includes the
  Cilium chart and CLI. A weekly CI job builds a bundle with every add-on and
  checks it.

### Changed

- The manifest, chart and image saving steps of `offline_stage` moved to
  `tasks/offline_manifests.yml` and `tasks/offline_save.yml`, shared with the
  new build; their behavior is unchanged.

## [3.3.0] - 2026-11-05

### Added

- Velero add-on (`kubernetes_velero_enabled`, chart 12.2.3 with the AWS
  plugin v1.14.4): backups of all namespaces and, with the node agent, of the
  volume data to S3-compatible storage such as MinIO, with a daily schedule.
  The role creates the `velero` namespace with the privileged Pod Security
  profile for the node agent, hides the S3 keys from the output, and stages
  the chart, images and CRD job image in the offline bundle.
- Renovate runs weekly from `.github/workflows/renovate.yml`, since the
  Renovate app is not installed; it proposes updates of the pinned versions.

## [3.2.0] - 2026-11-04

### Added

- Optional add-ons, installed with Helm from pinned charts and off by default
  (see `docs/addons.md`):
  - Traefik ingress controller (`kubernetes_ingress_enabled`, chart 42.3.0)
    with a NodePort (30080/30444) or LoadBalancer service, as the default
    IngressClass.
  - cert-manager with its CRDs (`kubernetes_cert_manager_enabled`, v1.21.3)
    and a `selfsigned` ClusterIssuer.
  - Argo CD (`kubernetes_argocd_enabled`, chart 10.12.1) without Dex, with a
    ClusterIP or NodePort service.
- `addons` tag to install or update only the add-ons.
- The offline bundle stages the charts of the enabled add-ons; their images
  are staged with the other running images.
- Preflight check that every NodePort (registry, Headlamp, add-ons) is in the
  NodePort range and unique.

## [3.1.1] - 2026-11-04

### Fixed

- The internal registry no longer fails pushes with HTTP 500 (`mkdir ...: file
  exists`) or verification with a stale 404. The replicas share one NFS-backed
  volume, so the Service now uses `sessionAffinity: ClientIP`, and the image
  build and verify tasks (including the Cilium mirror verify) retry.

## [3.1.0] - 2026-10-31

### Added

- `kubernetes_longhorn_enabled` and `kubernetes_registry_enabled` (both `true`
  by default) turn off Longhorn and the internal registry on small hosts. The
  registry needs Longhorn, so the role refuses the registry without it. The
  switches also cover version resolution, node removal, and the offline bundle.
- A `helm` tag and `tasks/helm.yml`, which install Helm on the controllers when
  the registry or Headlamp is enabled.

### Changed

- Helm moved out of `cilium_offline.yml`, so Headlamp no longer needs the
  registry tags to find `/usr/local/bin/helm`.

### Fixed

- Start Keepalived and HAProxy on the first controller right after
  `kubeadm init`, so the API VIP answers before the Cilium install. Before,
  `cilium install` failed with "no route to host" on the VIP.
- Wait only for the Cilium agent and operator during bootstrap. Hubble Relay
  and UI cannot schedule on the tainted controller before workers join, so
  `cilium status --wait` always timed out; `observability.yml` still waits for
  the full status after the nodes have joined.
- Detect an existing Cilium installation by its DaemonSet instead of
  `cilium status`, so a re-run does not try to install it a second time.
- Install `cri-tools` so `crictl` exists, online and from the offline bundle.
  The etcd backup service failed with "crictl: command not found" because the
  `kubeadm` package no longer depends on it.
- Apply the networking sysctls when `ip_forward` is still 0, even if the file
  is already in place. After a failed run the handler never ran, and
  `kubeadm join` stopped on the preflight check.
- Wait for the `longhorn-csi-plugin` DaemonSet before patching it. Longhorn
  creates it after the manager is ready, so the patch failed with `NotFound`.

## [3.0.0] - 2026-10-30

This is a major release: the next run can rename machines and move node
services to the inventory addresses. Read the upgrade notes first.

### Added

- `kubernetes_manage_hostname` (default `true`) sets each machine's hostname
  to its inventory host name.
- `kubernetes_node_ip` sets a node's cluster address per host when it differs
  from `ansible_host`, for example when Ansible connects over a management
  network or a DNS name.
- Preflight checks that inventory names are valid node names, that cluster
  addresses are unique, and that each address is configured on its node.

### Changed

- Every component uses the node's cluster address from the inventory instead
  of the address on the default route: kubelet (`--node-ip`), the API server
  and etcd on the first and joining controllers, HAProxy backends, Keepalived
  peers, the registry host entry, and the firewall. The API VIP defaults to
  the interface that holds that address.
- etcd backup files are named after the inventory host name.
- The docs and architecture diagram no longer present `kube-cp01`-style names
  as fixed; they are examples, and the inventory decides the names.

### Upgrade notes

- On an existing cluster, check that each node's `ansible_host` (or
  `kubernetes_node_ip`) is the address the cluster already uses. If a node's
  default-route address differs, the next run moves kubelet, HAProxy, and
  Keepalived to the inventory address.
- Machine hostnames change to the inventory names on the next run. Set
  `kubernetes_manage_hostname: false` to keep the current hostnames.

## [2.1.1] - 2026-10-30

### Changed

- The architecture diagram (`docs/architecture.svg` and its draw.io source)
  shows the current role: pinned upstream sources, the offline bundle, API
  server hardening and etcd backups on the controllers, the image builds in
  the internal registry, and the cluster add-ons (metrics-server, Hubble,
  Headlamp, optional kube-prometheus-stack).

### Fixed

- The third worker in the architecture diagram is labelled `kube-wl03`
  instead of `kube-ws03`.

## [2.1.0] - 2026-10-30

### Added

- Skeleton Dockerfiles (`ubuntu-base`, `nginx-static`) that the
  `registry_builds` tag builds with Buildah on the registry node and pushes to
  the internal registry, where every node can pull them without credentials.
  Add your own images with `kubernetes_registry_builds`.
- Guide for importing images built elsewhere into the internal registry
  (`docs/importing-images.md`).

## [2.0.1] - 2026-10-30

### Added

- Quick start guide for online and offline installations
  (`docs/quickstart.md`).

### Changed

- CI uses `actions/checkout` v7 and `actions/setup-python` v7.

## [2.0.0] - 2026-10-30

This is a major release: it changes defaults that affect running clusters.
Read the upgrade notes below before running it against an existing cluster.

### Added

- Pinned versions for Kubernetes, Cilium, the Cilium CLI, Helm, Longhorn,
  metrics-server, and kube-prometheus-stack, with `latest` as an opt-in.
- apt holds on `kubelet`, `kubeadm`, and `kubectl`.
- Rolling upgrade flow (`examples/upgrade.yml`, `upgrade` tag) with drain,
  etcd snapshot, version-skew checks, and optional Cilium upgrade.
- API server hardening: audit logging, encryption of Secrets at rest, and
  Pod Security admission defaults (`baseline` enforced), configured through a
  kubeadm configuration file. Existing clusters get it through the upgrade
  flow.
- Scheduled etcd snapshots with PKI archives on every controller, and a
  restore guide.
- Optional nftables host firewall (`kubernetes_firewall_enabled`).
- metrics-server, Hubble Relay and UI, and optional kube-prometheus-stack.
- Headlamp web UI (`headlamp` tag), the maintained successor of the archived
  Kubernetes Dashboard. It has no cluster permissions of its own, uses a
  ClusterIP service by default, and comes with an optional `headlamp-admin`
  sign-in account.
- Offline bundle staging (`offline_stage` tag) and offline installation mode
  (`kubernetes_offline_mode`).
- Node removal flow (`examples/remove-node.yml`) with Longhorn replica
  eviction.
- Role argument specifications in `meta/argument_specs.yml`.
- Renovate configuration for the pinned versions and Dependabot for GitHub
  Actions.
- Automatic release tagging: CI on `main` creates the tag and GitHub Release
  for the newest version in `CHANGELOG.md`.
- Template tests in `tests/operations.yml`, `nft` and `shellcheck` checks in
  CI, and `tests/idempotence.sh` for lab clusters.
- Guides for upgrades, hardening, etcd backup and restore, the firewall,
  scaling, offline installation, and troubleshooting.

### Changed

- `kubeadm init` now uses a generated configuration file
  (`/etc/kubernetes/kubeadm-config.yaml`) instead of command-line flags.
- Nodes that join an existing cluster install the Kubernetes release of the
  first controller, so a kubelet is never newer than the API server.
- Installed Kubernetes packages are no longer upgraded by normal runs;
  containerd and other OS packages are installed with `state: present`
  instead of `latest`.
- Join tokens and control-plane certificate uploads are created only when a
  node still needs to join. Tokens expire after one hour.
- Images already present in the internal registry are not copied again
  (`kubernetes_registry_images_force_refresh` restores the old behavior), and
  temporary manifests no longer report changes, so repeated runs are
  idempotent.
- The default registry images are pinned: `registry:2.8.3`, `ubuntu:26.04`,
  and `nginx:1.30.6` instead of `registry:2`, `ubuntu:latest`, and
  `nginx:stable`.
- The Longhorn manifest is stored in `/opt/kubernetes-offline/manifests`
  instead of `/tmp`.

### Upgrade notes

- Before running this version against an existing cluster, check that the
  pinned defaults match what runs today (`kubectl version`,
  `cilium version`, `kubectl -n longhorn-system get daemonset longhorn-manager -o wide`).
  If the cluster runs newer releases than the defaults, set the version
  variables to the running releases; Longhorn refuses downgrades.
- Hardening is applied automatically only to new clusters. Follow
  [API server hardening](docs/hardening.md#roll-the-settings-out-to-an-existing-cluster)
  to roll it out to an existing one.
- The default registry, Ubuntu, and NGINX image tags changed. Update
  workloads that use the old tags from the internal registry.
- Playbooks must still set `loginusername`; the argument specification now
  reports a missing value before any task runs.

## [1.0.0] - 2026-10-16

### Added

- Initial release: containerd, Kubernetes, and Cilium installation with
  HAProxy and Keepalived for a highly available API endpoint, and an internal
  registry on replicated Longhorn storage with offline staging of the Cilium
  chart and images.

[Unreleased]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.10.1...HEAD
[3.10.1]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.10.0...v3.10.1
[3.10.0]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.9.9...v3.10.0
[3.9.9]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.9.8...v3.9.9
[3.9.8]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.9.7...v3.9.8
[3.9.7]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.9.6...v3.9.7
[3.9.6]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.9.5...v3.9.6
[3.9.5]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.9.4...v3.9.5
[3.9.4]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.9.3...v3.9.4
[3.9.3]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.9.2...v3.9.3
[3.9.2]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.9.1...v3.9.2
[3.9.1]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.9.0...v3.9.1
[3.9.0]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.8.0...v3.9.0
[3.8.0]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.7.0...v3.8.0
[3.7.0]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.6.0...v3.7.0
[3.6.0]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.5.0...v3.6.0
[3.5.0]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.4.1...v3.5.0
[3.4.1]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.4.0...v3.4.1
[3.4.0]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.3.0...v3.4.0
[3.3.0]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.2.0...v3.3.0
[3.2.0]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.1.1...v3.2.0
[3.1.1]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.1.0...v3.1.1
[3.1.0]: https://github.com/636B65/ansible-role-kubernetes/compare/v3.0.0...v3.1.0
[3.0.0]: https://github.com/636B65/ansible-role-kubernetes/compare/v2.1.1...v3.0.0
[2.1.1]: https://github.com/636B65/ansible-role-kubernetes/compare/v2.1.0...v2.1.1
[2.1.0]: https://github.com/636B65/ansible-role-kubernetes/compare/v2.0.1...v2.1.0
[2.0.1]: https://github.com/636B65/ansible-role-kubernetes/compare/v2.0.0...v2.0.1
[2.0.0]: https://github.com/636B65/ansible-role-kubernetes/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/636B65/ansible-role-kubernetes/releases/tag/v1.0.0
