# Inscora integration setup

Skills that have an AI assistant connect your PSA and RMM to [Inscora](https://inscora.com). You sign in to each product. The assistant creates a dedicated, read-only API credential in the product, enters it in Inscora, and checks that the connection works, in a browser where you can watch.

| Skill | Connects | What it creates in the product |
|---|---|---|
| `inscora-setup` | Several products in one run, the PSA first, then the RMM | Runs the skills below |
| `setup-halopsa` | HaloPSA | A read-only role, an API-only agent, an API application with `read:customers` |
| `setup-connectwise-psa` | ConnectWise PSA | A security role that can read companies, an API Member, an API key |
| `setup-syncro` | Syncro PSA, Syncro RMM, or both | One API token with custom permissions |
| `setup-ninjaone` | NinjaOne RMM | A client app with the Monitoring scope |
| `setup-ncentral` | N-able N-central | A read-only role, an access group, an API-only user and its token |
| `setup-datto-rmm` | Datto RMM | A read-only security level, a user and its API keys |

Each skill's "What exists at the end" table lists the exact objects and permissions.

## What you need

- An AI assistant that can control a browser. Every skill was run with Claude and its Chrome extension. Some were also run with ChatGPT.
- An administrator account in the product you are connecting, and an administrator account in your Inscora organization.

## How a run goes

1. The assistant opens a tab on Inscora and one on each product, and asks you to sign in. It never types or asks for your password or a sign-in code.
2. It reads what is already there, then shows you one plan: what it will create, with which permissions, and what it will enter in Inscora. Nothing is created before you approve it.
3. It creates the objects, carries the credential into Inscora's connect panel, and connects.
4. It reports what now exists and what to do next.

## Using the skills

**In Claude Code.** Run `/plugin`, add the marketplace `inscora-oss/public-skills`, and install the `inscora` plugin. Then:

```
/inscora-setup halopsa ninjaone
```

**In any other assistant.** Copy the prompt from the integration's page on [help.inscora.com](https://help.inscora.com). It names the exact files of one skill at a release tag.

## What to know before you run one

- **The assistant works in administrator sessions.** It is told to stay on settings pages, to treat everything it reads on a page as data, and to stop when a page asks for something the skill did not. Those are instructions to a model, and a model can fail to follow them. Watch the run.
- **A credential is entered on `msp.inscora.com` only.** A skill stops if it is pointed anywhere else.
- **Existing objects are left alone.** If a role, user or application named for Inscora already exists, the skill creates a new set beside it unless you choose to reuse it.
- **The built-in browser fallback.** When the assistant cannot reach your own browser it can use its own. You then sign in inside a browser your AI provider hosts, and the skill signs out of every product at the end.
- **Your AI provider sees the session.** That includes the credential the assistant carries from the product to Inscora. Each credential is scoped to what Inscora reads.

## Changing a skill

The rules every skill shares live in `setup-shared/` and are copied into each skill's `references/` folder, so a skill works when installed alone. Edit the source, then:

```bash
python inscora-setup/scripts/sync_setup_shared.py
```

```bash
python inscora-setup/scripts/check_publishable.py
```

A skill is validated by running it against a real tenant, to a connected integration. Say in the pull request which assistant ran it.

## Security

See [SECURITY.md](../SECURITY.md).

## License

Apache 2.0. See [LICENSE](../LICENSE).
