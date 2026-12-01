# Pull request review example

Open a pull request against `main` to request an AgentCore review. The reviewer posts its decision on the PR. GitHub also runs the pagination doctest. Once both checks pass and the branch is up to date with `main`, the reviewer can squash-merge the reviewed commit.

To reproduce the pagination check locally, run `python3 -I -m doctest -v examples/pagination.py`.

### When you disagree with a review

If AgentCore withholds approval, a human with write access other than the PR author can use **Files changed → Review changes → Approve**. Start the review body with `/override-agentcore` followed by a reason on the same line. Inspect the exact changes first. The app records the reviewer and reason, and the override applies only to that PR head. The pagination doctest must still pass and the branch must be up to date.

![A model approval or an independent human override satisfies AgentCore review. Merging also requires the pagination doctest and an up-to-date branch.](docs/merge-requirements.png)
