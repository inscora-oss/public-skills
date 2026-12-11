---
name: setup-ninjaone
description: >
  Connect NinjaOne RMM to Inscora for an MSP by driving the user's own browser: create a
  read-only API client app in NinjaOne, then enter its client ID and secret in Inscora
  and verify the connection. Use when the user asks to set up, connect, enable or
  configure the NinjaOne / NinjaRMM / Ninja integration in Inscora, or runs
  `/setup-ninjaone`. Do not use to link clients to NinjaOne organizations or to rotate an
  existing secret.
---

# Set up the NinjaOne RMM integration

The user signs in to NinjaOne and to Inscora. You do the rest in their browser.

Read `<path-to-skill>/references/operating-rules.md` and
`<path-to-skill>/references/inscora-app.md` before anything else. They are part of this
skill.

Manual guide, for current screenshots and as the hand-off when you must stop:
<https://help.inscora.com/en/article/ninjaone-credentials> and
<https://help.inscora.com/en/article/ninjaone-setup>.

## Inputs

- `inscora-url` (optional): base URL of the Inscora MSP app. See `inscora-app.md`.

## What exists at the end

| Where | What |
|---|---|
| NinjaOne | Client app `Inscora API Client`: platform "API Services", scope "Monitoring" only |
| Inscora | NinjaOne RMM under "Configured Integrations", `ACTIVE` |

## Workflow

### 1. Preflight (read only)

1. **Inscora.** Open the Integrations page. If NinjaOne RMM is already under
   "Configured Integrations", run its test; if it passes, report and stop.
2. **NinjaOne sign-in.** Follow "Getting to the sign-in page" in the operating rules.
   Starting address: `https://app.ninjarmm.com`. Other regions sign in at
   `eu.ninjarmm.com`, `ca.ninjarmm.com`, `oc.ninjarmm.com` and `us2.ninjarmm.com`; say
   so when you hand over, so the user can switch in the tab. The **Instance URL** is
   the scheme and host of the signed-in tab, region included, for example
   `https://ca.ninjarmm.com`. Never assume the region. NinjaOne is served from
   `ninjarmm.com`: if the signed-in tab is on any other domain, stop.
3. **Role.** Open "Administration" > "Apps" > "API". If it is not available, the
   account is not a NinjaOne system administrator: stop.
4. **Existing app.** On "Client App IDs", look for `Inscora API Client`. Follow "What already exists" in the operating rules: by default create a new set
   under the next free name and leave these untouched.
5. Post the plan and wait for the go-ahead.

### 2. Create the client app

"Administration" > "Apps" > "API" > "Client App IDs" > "Add".

| Field | Value |
|---|---|
| "Application Platform" | "API Services" |
| "Name" | `Inscora API Client` |
| "Redirect URIs" | `https://api.inscora.com` (NinjaOne does not accept an empty list) |
| "Scopes" | "Monitoring" only. Leave "Management" and "Control" unticked. |
| "Allowed Grant Types" | "Authorization Code", "Client Credentials", "Refresh Token" |

Click "Save". NinjaOne shows the client secret once in a dialog. Read it **now**, then
close the dialog. Then read the app's "Client ID" from the "Client App IDs" list.

**Check:** the list shows `Inscora API Client`; reopen it and confirm the only scope is
"Monitoring".

### 3. Connect in Inscora

Click "Connect" on the NinjaOne RMM card.

| Inscora field | Value |
|---|---|
| "Instance URL" | host of the NinjaOne tab, region included, for example `https://ca.ninjarmm.com`. If the field refuses it, enter the host alone (`ca.ninjarmm.com`). |
| "Client ID" | from step 2 |
| "Client secret" | from step 2 |

Click "Connect".

- **Success:** NinjaOne RMM appears under "Configured Integrations" with `ACTIVE`.
- **Rejected:** check the Instance URL's region against the NinjaOne tab and that
  "Client Credentials" is among the app's grant types. If both are right, the secret
  was misread: open the app, generate a new secret, read it, and retry.

### 4. Report

Follow "Final report" in the operating rules. Next step for the user: on the NinjaOne
RMM page in Inscora, clients Inscora could not match automatically show "Activate" to
link them to a NinjaOne organization.
