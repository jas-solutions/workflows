# Educational Documentation

This is my personal educational documentational. Here I keep the lessons I learned with Maximilian Schwarzmüllers Udemy course [GitHub Actions - The Complete Gudie](https://www.udemy.com/share/107oRA3@DlzXmd9tRPuiJkc0Bw1UHoqNmpO4paP89V2E2B5udgr64v6oE2lL6ibxz6jSZFcJ/)

## Worfklows

```yaml
# 1. How do you call your workflow?
name: First Job # individual
# 2. When is the workflow triggered? workflow_dispatch -> manual click on "run workflow" in Actions section
on: workflow_dispatch
# 3. Which jobs will be executed in this workflow?
jobs:
# 4. What is the name of the job?
  first-job: # individual
# 5. Which OS does the runner use?
    runs-on: ubuntu-latest
# 6. Which steps does this Job of the workflow take?
    steps:
# 7. what is the name of the first step of the first job of this workflow?
      - name: first step # indiviual
# 8. What does the first step of the first job of this workflow action?
        run: echo "first step" # bash script or action
      - name: second step # individual
        run: echo "second step" # bash scirpt or action
```

### Workflow Triggers
There are several possibilities to trigger a workflow. The key to choose a trigger is called `on` 

| Event | When is it triggered? | Typical use case |
| --- | --- | --- |
| `push` | Whenever commits or tags are pushed to the repository. | Tests, linting, Docker build & push to `ghcr.io` |
| `pull_request` | When a PR is opened, updated (`synchronize`), or reopened (`reopened`). Runs in the context of the PR branch without access to repo secrets (safe for forks). | CI checks, code quality before merging |
| `pull_request_target` | Similar to `pull_request`, but runs in the context of the **base/target branch** (with access to secrets). *Caution: Security risk with untrusted forks!* | Setting PR labels or bot comments on external PRs |
| `workflow_dispatch` | **Manually** via the "Run workflow" button in the Actions tab (or via GitHub CLI/API). Supports optional `inputs`. | Manual deployments, maintenance scripts, debugging |
| `schedule` | **Scheduled** using POSIX cron syntax (always runs in UTC). | Nightly security scans, backups, reports |
| `workflow_run` | When **another workflow** reaches a specific status (e.g., `completed` or `requested`). | Chaining workflows (e.g., build finished → start deploy) |
| `workflow_call` | When this workflow is **called** by another workflow. | Reusable workflows / templates |
| `repository_dispatch` | By an **external event** via the GitHub REST API (webhook). | External tools triggering a build or deploy |
| `release` | When a release is created, published (`published`), edited, etc. | Versioning, release notes, production deployments |
| `issues` / `issue_comment` | When issues are created/edited/labeled or someone comments on an issue or PR. | Issue triage, automated replies, ChatOps commands |
