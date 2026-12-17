# Marketplace example

One source repository, shared skills, and separate native packages for GitHub
Copilot and Microsoft 365 Copilot. This is a small MIT-licensed teaching example,
not a universal plugin converter or a production deployment service.

[Read the interactive comparison](https://ericchansen.github.io/marketplace-example/)
for package shapes, requirements, build paths, and distribution boundaries.

| Example | GitHub Copilot | M365 Copilot | Runtime status |
| --- | --- | --- | --- |
| clear-writing | Agent Skills plugin | Skills-only app package | Not yet verified |
| action-items | Agent Skills plugin | Skills-only app package | Not yet verified |
| session-counter | Experimental CLI/app extension plugin | Not supported | See verification below |
| writing-coach | Not included | Declarative-agent app package | Not yet verified |

The GitHub catalog is not an M365 registry. Both hosts consume the same canonical
`SKILL.md` files, but their manifests, installation, governance, and runtimes differ.
Do not assume VS Code or cloud agents support the extension just because CLI does.

## GitHub installation

After the example PR is merged into this repository's default branch:

```text
copilot plugin marketplace add ericchansen/marketplace-example
copilot plugin install clear-writing@marketplace-example
copilot plugin install action-items@marketplace-example
copilot plugin install session-counter@marketplace-example
```

Start a fresh session. Ask to simplify supplied text or extract actions from
supplied notes. These skills require no external tools, files, or connectors.

For the counter, enable experimental extensions and approve the host's normal
trust/permission prompts. Ask Copilot to call `marketplace_example_counter`
twice: it should return `1`, then `2`. Reloading the extension resets its state.
Extensions execute code with your privileges; review the source before loading.

For temporary development loading, use the absolute plugin path:

```text
copilot --plugin-dir "<checkout>\plugins\session-counter" --experimental
```

On Unix, use the equivalent native path. Do not copy the extension into another
discovery directory or install the same extension twice.

## Build and inspect M365 packages

Python 3.13+, Node.js 24+, and Git are sufficient for local development:

```text
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests
node --test
python scripts/build.py
python scripts/validate.py
python scripts/mock_release.py
```

`build.py` uses Python's standard library. It packages each `m365/<name>/`
wrapper, generates required PNG icons, and includes canonical skill bytes from
`plugins/<name>/skills/`. It does not import GitHub-specific extension code.
Generated ZIPs and commit/version/SHA-256 provenance are in ignored `build/`.
No tenant identifiers, token caches, or environment files are included.

`validate.py` fetches the public native JSON schemas and checks manifests and
catalog references. This needs internet access to those schema hosts, but no
tenant account. These checks do **not** establish service acceptance, complete
platform validation, skill execution, or administrator approval.

Release tags publish those ZIPs and provenance to GitHub Releases. No workflow
installs them into M365. A future authorized consumer can upload a package using
the [M365 distribution routes](https://learn.microsoft.com/en-us/copilot/cowork/cowork-plugin-development).
If adapting this sample for deployment, assign your own stable app IDs and
publisher metadata rather than updating the sample app identities.

## CI/CD demonstration

The **Packages and mock promotion** workflow runs builds, package checks and
tests on Linux and Windows. It then downloads the built artifacts, checks their
hashes and identities, and reports:

1. Personal test installation: **simulated, not deployed**.
2. Runtime verification: **not performed**.
3. Organization-catalog submission: **illustrative only, not submitted**.

The workflow can also be started manually after it reaches the default branch.
It uses no M365 credentials, WIQD login, deployment APIs, or GitHub deployment
records. A green run means the local checks and simulation ran, not that an app
was deployed. Mock output is not a deployment receipt.

For a real organization, retain this separation: untrusted PR checks without
secrets; trusted package publication; an explicitly authorized personal test;
runtime evidence; then a separately authorized catalog submission and admin
review. Approval and assignment are not implied by submission. Protect the
deployment environment and credentials, preserve stable identities/versions,
and inspect uncertain operations before retrying.

[WIQD](https://microsoft.github.io/wiqd/getting-started/ci-cd-pipelines/) is a
candidate for the future live stages, not required to run this mock.
Its [pipeline authentication](https://microsoft.github.io/wiqd/getting-started/ci-cd-authentication/)
currently describes delegated credentials, not app-only/OIDC; refresh-token mode
is documented as development work, not released or fully validated.
Qualify the exact released CLI, tenant policy and runner before enabling live
deployment. This sample intentionally configures no auth or acceptance of terms.

## Verification

Automated checks exercise canonical skill inclusion, package boundaries,
deterministic ZIP output, bad references/version drift, artifact tampering and
the counter's state behavior. They do not prove model adherence to skills or
registration of the extension in a real host. No M365 runtime deployment or
test is performed by this repository.

Suggested manual prompts:

- Clear writing: `Simplify: The rollout must not proceed unless both checks pass.`
  Preserve the negation and the requirement for both checks.
- Action items: `Extract actions: We agreed to review the draft. No owner or date was assigned.`
  Return the action with both missing fields marked `Not specified`.
- Writing coach: paste a paragraph into the deployed agent and check that its
  revision preserves the facts. This requires separately authorized deployment.

## Privacy and terms

This repository provides source code under the [MIT license](LICENSE), without
warranty. It operates no backend and adds no telemetry. Scripts run locally or
in your GitHub Actions runner. Content given to Copilot remains subject to your
host's data handling, licensing, and tenant policies. These example notices are
not production legal advice.

## Static comparison website

The public [comparison site](https://ericchansen.github.io/marketplace-example/)
is plain HTML, CSS and JavaScript in `docs/index.html`, with no framework,
external dependencies, backend or telemetry. Open that file locally to preview.
The source links pin the example revision so they remain usable while PR #1
is unmerged.

GitHub Pages publishes the `/docs` folder from `feat/cross-host-examples`
using native branch publishing; no custom deployment workflow is needed.
Pushes to that source branch republish the website, not the plugins.
Keep the publishing branch until Pages is deliberately pointed at a replacement
branch containing `docs/`. After the PR is merged, a maintainer can change the
Pages source to `main` and refresh the pinned example links.
See [GitHub's publishing-source instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## Specifications

- [Agent Skills](https://agentskills.io/specification)
- [GitHub plugins and marketplace](https://docs.github.com/en/copilot/reference/plugin-and-marketplace-reference)
- [GitHub extensions](https://docs.github.com/en/copilot/concepts/customizations/extensions)
- [M365 plugins](https://learn.microsoft.com/en-us/copilot/cowork/cowork-plugin-development)
- [M365 declarative agents](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/declarative-agent-manifest-1.9)
