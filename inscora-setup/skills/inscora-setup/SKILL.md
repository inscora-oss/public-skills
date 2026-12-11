---
name: inscora-setup
description: >
  Set up an MSP's Inscora integrations end to end by driving the user's own browser: the
  PSA first, then the RMM, creating the API credentials in each
  product and connecting them in Inscora. Use when the user asks to set up Inscora, get
  started with Inscora, connect their integrations, or runs `/inscora-setup`, with or
  without naming the products (for example `/inscora-setup halopsa ninjaone`). For a
  single named product, the matching `setup-<product>` skill can be used directly.
---

# Set up Inscora integrations

The user signs in to each product. You create the credentials in each one and connect
them in Inscora, in their browser, while they watch.

Read `<path-to-skill>/references/operating-rules.md` and
`<path-to-skill>/references/inscora-app.md` before anything else. They are part of this
skill.

## Inputs

Arguments are product names in any order, plus an optional `inscora-url`.

| Argument (and aliases) | Kind | Skill |
|---|---|---|
| `halopsa` (`halo`) | PSA | `setup-halopsa` |
| `connectwise-psa` (`connectwise`, `cw`, `manage`) | PSA | `setup-connectwise-psa` |
| `syncro-psa` | PSA | `setup-syncro` with scope `psa` |
| `syncro-rmm` | RMM | `setup-syncro` with scope `rmm` |
| `syncro` | PSA, RMM or both | `setup-syncro` with no scope, so it asks which |
| `ninjaone` (`ninja`, `ninjarmm`) | RMM | `setup-ninjaone` |
| `ncentral` (`n-central`, `n-able`) | RMM | `setup-ncentral` |
| `datto-rmm` (`datto`) | RMM | `setup-datto-rmm` |

Products without a skill yet (Autotask, Microsoft 365, Atera, ConnectWise RMM and others):
say so, link <https://help.inscora.com/en/article/integrations>, and carry on with the
rest.

A product name that can mean more than one Inscora integration is never narrowed by
assumption: the choice goes in the go-ahead prompt.

## Workflow

### 1. Work out what to set up

1. Open the Inscora Integrations page (sign-in hand-off if needed) and read which
   integrations are already under "Configured Integrations".
2. If the user named products, use those.
3. If they named none, use "Handing over to the user" to ask which PSA and RMM they
   use. Offer the supported names. Skip any category already configured.
4. Drop every product that is already configured and passes its test.

### 2. Order

Run the PSA first, then the RMM, skipping what is not in scope.

The PSA comes first because it is what brings the client list into Inscora; the RMM
attaches to those clients. If no PSA is in scope and none is configured, say once that
clients will have to be imported another way (CSV on the Clients page) and continue.

### 3. One combined plan, one go-ahead

Run the preflight section of each skill in scope first: every product signed in, every
role checked, every existing object found. Open every product's sign-in page yourself, one
tab each, as "Getting to the sign-in page" in the operating rules says, and ask for
all the sign-ins in one native hand-over when supported. This lets the user sign in
once per product at the start.

Then use "Handing over to the user" for one go-ahead covering every product. Include
what will be created where, with which permissions, and what goes into Inscora. A product whose
preflight failed (no sign-in, missing role) is listed as skipped with the reason; the
others still go ahead.

### 4. Run each skill

Invoke each skill in order, telling it the user already approved the combined plan so
it does not ask again. Finish one product completely, including its verification in
Inscora, before starting the next. If one stops on a stop condition, record it and
continue with the next product; do not abandon the run.

### 5. Combined report

One table, one row per product: result, what was created in the product, what expires
and when. Then the next steps, in order:

1. import clients from the PSA ("Clients" > "Import Clients"),
2. link clients on the RMM page.

For any product that was skipped or stopped, give the manual guide link from its skill.
