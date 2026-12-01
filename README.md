# Pull request review example

Open a pull request against `main` to request an AgentCore review. The reviewer posts its decision on the PR. GitHub also runs the pagination doctest. Once both checks pass and the branch is up to date with `main`, the reviewer can squash-merge the reviewed commit.

To reproduce the pagination check locally, run `python3 -I -m doctest -v examples/pagination.py`.
