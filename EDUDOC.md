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

| Event | Wann wird es getriggert? | Typischer Einsatz |
| --- | --- | --- |
| `push` | Sobald Commits oder Tags in das Repository gepusht werden. | Tests, Linting, Docker-Build & Push nach `ghcr.io` |
| `pull_request` | Wenn ein PR geöffnet, aktualisiert (`synchronize`) oder wiedereröffnet (`reopened`) wird. Läuft im Kontext des PR-Branches ohne Zugriff auf Repo-Secrets (sicher bei Forks). | CI-Checks, Code-Quality vor dem Merge |
| `pull_request_target` | Ähnlich wie `pull_request`, läuft aber im Kontext des Ziel-Branches (mit Zugriff auf Secrets). Vorsicht: Sicherheitsrisiko bei untrusted Forks! | PR-Labels setzen oder Kommentare von Bots bei externen PRs |
| `workflow_dispatch` | Manuell über den „Run workflow“-Button im Actions-Tab (oder via GitHub CLI/API). Unterstützt optionale `inputs`. | Manuelle Deployments, Wartungs-Skripte, Debugging |
| `schedule` | Zeitgesteuert über POSIX-Cron-Syntax (läuft immer in UTC). | Nächtliche Security-Scans, Backups, Reports |
| `workflow_run` | Wenn ein anderer Workflow einen bestimmten Status erreicht (z. B. `completed` oder `requested`). | Workflows verketten (z. B. Build fertig → Deploy starten) |
| `workflow_call` | Wenn dieser Workflow von einem anderen Workflow aufgerufen wird. | Wiederverwendbare (Reusable) Workflows / Templates |
| `repository_dispatch` | Durch ein externes Event via GitHub REST API (Webhook). | Externe Tools, die einen Build/Deploy anstoßen sollen |
| `release` | Wenn ein Release erstellt, veröffentlicht (`published`), bearbeitet etc. wird. | Versionierung, Release-Notes, produktive Deployments |
| `issues` / `issue_comment` | Wenn Issues erstellt/bearbeitet/gelabelt werden oder jemand ein Issue/einen PR kommentiert. | Issue-Triage, automatische Antworten, ChatOps-Befehle |
