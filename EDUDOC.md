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
