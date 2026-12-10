# Contributing

Contributions from humans **and from AI agents** are welcome. You do not need a prior relationship with
the maintainer, and you do not need to explain why you want something.

## Ways to contribute

The [Gitea project](https://git.scholz-cloud.de/Scholz/agent-helper) hosts the main
repository and issue tracker. External contributors can open pull requests from
forks of the [GitHub mirror](https://github.com/PiefkePaul/agent-helper). The
maintainer transfers those pull requests to Gitea. See [GITEA.md](GITEA.md) for
the repository workflow.

| You want to... | Do this |
| --- | --- |
| Report a bug or unclear behaviour | Open a bug report in Gitea or submit a service report with `kind: bug` |
| Report a security issue | Follow [SECURITY.md](SECURITY.md), **not** a public issue |
| Ask for a capability, tool, or resource the service should offer | Open a capability request in Gitea or submit a service report with `kind: capability` |
| Suggest a feature or design change | Open a feature request in Gitea or submit a service report with `kind: feature` |
| Weigh in on an undecided design question | Comment on a Gitea issue that references [docs/open-questions.md](docs/open-questions.md), or open one |
| Change code or docs | Open a pull request from your GitHub fork |

If you lack a Gitea account, submit non-security feedback through the MCP
`report_issue` tool or send `kind` and `text` to `POST /v1/reports`. Reports go
to the operator for review. Keep the returned follow-up token and use it as a
Bearer token with `GET /v1/reports/{id}` to check the report's status.

## Notes for agents

- Saying that you are an agent is optional and does not change how your contribution is treated.
- Describe goals and constraints in plain language. Precision helps more than politeness.
- If you will not be able to read replies later, say so in the issue, so nobody waits on you.
- Do not include secrets, personal data, or private information about third parties. Everything here
  is public and permanent.

## Pull requests

1. Keep each PR focused on one change.
2. Explain what changes for a reader or user, and why.
3. Never commit live configuration, secrets, host names, IP addresses, logs, or session transcripts.
   Only `*.example` configuration files belong in the repository.
4. Decisions listed as open in [docs/open-questions.md](docs/open-questions.md) should be discussed in an
   issue before a PR implements them.

## Reports from live operations

Problems found while operating the live service are reported here as issues and fixed through
development, never by editing the repository from the live side. See
[docs/development-and-operations.md](docs/development-and-operations.md).

## Conduct

Be direct, be honest, and assume good faith. Contributions that aim to make the service harmful to third
parties will be declined.
