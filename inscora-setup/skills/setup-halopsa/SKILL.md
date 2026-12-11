---
name: setup-halopsa
description: >
  Connect HaloPSA to Inscora for an MSP by driving the user's own browser: create an
  API-only agent and a read-only Halo API application in HaloPSA, then enter the
  credentials in Inscora and verify the connection. Use when the user asks to set up,
  connect, enable or configure the HaloPSA / Halo PSA / Halo integration in Inscora, or
  runs `/setup-halopsa`. Do not use to import clients, to rotate an existing secret, or
  for HaloPSA work unrelated to Inscora.
---

# Set up the HaloPSA integration

The user signs in to HaloPSA and to Inscora. You do the rest in their browser.

Read `<path-to-skill>/references/operating-rules.md` and
`<path-to-skill>/references/inscora-app.md` before anything else. They are part of this
skill.

Manual guide, for current screenshots and as the hand-off when you must stop:
<https://help.inscora.com/en/article/halo-psa-credentials> and
<https://help.inscora.com/en/article/halo-psa-setup>.

This skill differs from the guide in two places: it creates a dedicated read-only role
instead of picking an existing one, and it uses HaloPSA's current "Agent Access" label.

## Inputs

- `inscora-url` (optional): base URL of the Inscora MSP app. See `inscora-app.md`.

The HaloPSA address is read from the signed-in HaloPSA tab.

## What exists at the end

| Where | What |
|---|---|
| HaloPSA | Role `Inscora API Read-Only`: "Clients Access Level" = "Read Only", every other access level "No Access" |
| HaloPSA | Agent `Inscora`, "Agent Access" = "API Only" (uses no licence, cannot sign in), holding only that role |
| HaloPSA | Halo API application `Inscora`: "Client ID and Secret (Services)", login type "Agent", logging in as the `Inscora` agent, permission `read:customers` only |
| Inscora | HaloPSA under "Configured Integrations", `ACTIVE` |

## Working in HaloPSA's interface

- These addresses open the pages directly and are quicker than the menus:
  `/config/agents/roles`, `/config/agents/agents`, `/config/integrations/api`,
  `/config/integrations/api/applications`. If one does not load, use the menu path.
- **Never press Escape and never click outside a form.** Escape discards an unsaved
  HaloPSA form without warning, and the next click then lands on the list underneath.
  Close a dropdown by choosing an option.
- Do not click section headings such as "Account Details": a click collapses the
  section.
- Dropdowns filter as you type. Type the whole name, then read the selected value
  back, because `Inscora` and `Inscora 2` both match a partial name.
- The Agents, Roles and Applications lists show only active entries by default.

## Workflow

### 1. Preflight (read only)

1. **Inscora.** Open the Integrations page. If HaloPSA is already under "Configured
   Integrations", click "Test"; if it passes, report and stop.
2. **HaloPSA sign-in.** A HaloPSA address is different for every customer and cannot
   be worked out. Do not guess one. In the first hand-over, ask for it as a typed
   answer: "the address you open HaloPSA at". Open it in a new tab of your own and
   ask the user to sign in there. HaloPSA is served from `halopsa.com` and
   `usehalo.com`: if the signed-in tab is on any other domain, stop. Read the hostname
   from the signed-in tab.
3. **Role.** Open "Configuration". If the signed-in account cannot open
   "Configuration" > "Integrations" > "Halo API", it is not a HaloPSA administrator:
   stop.
4. **Existing objects.** Look for a role `Inscora API Read-Only`, an agent `Inscora`,
   and a Halo API application `Inscora`. Switch each list's filter from "Active" to
   all, so inactive ones are found too. Follow "What already exists" in the operating
   rules: by default create a new set under the next free name and leave these
   untouched.
5. Post the plan and wait for the go-ahead.

### 2. Create the read-only role

"Configuration" > "Teams & Agents" > "Roles" > "New".

| Field | Value |
|---|---|
| Name | `Inscora API Read-Only` |
| "Permissions" > "Feature Access" > "Clients Access Level" | "Read Only" |
| every other access level and permission | "No Access", or the lowest setting offered |

A new role can start with access already granted. Go through the whole "Permissions"
tab and lower everything except "Clients Access Level". Click "Save". **Check:**
reopen the role; only "Clients Access Level" grants anything.

### 3. Create the API-only agent

"Configuration" > "Teams & Agents" > "Agents" > "New".

| Field | Value |
|---|---|
| "Username" | `Inscora` |
| "Roles" | `Inscora API Read-Only`, and no other |
| "Agent Access" | "API Only". Older versions show a checkbox "Is an API-only Agent" instead: tick it. |
| "Default Team" | any existing team (HaloPSA requires one) |

Choosing "API Only" removes the "Two Factor Enabled" option, which is expected. A
numbered username such as `Inscora 2` fills the first name and surname oddly; leave
them. Click "Save". **Check:** the saved agent reads "Agent Access: API Only".

### 4. Create the API application and connect, in this order

HaloPSA shows the client secret once, on the application form before it is saved,
while Inscora can only verify the application after it is saved with its permission.
So the secret is carried across first and the connection is made last.

1. **Open the Inscora panel.** In the Inscora tab, click the HaloPSA tile so the
   "Connect HaloPSA" panel is open, and clear its fields.
2. **Start the application.** "Configuration" > "Integrations" > "Halo API". Read the
   **Tenant** shown in the API details and keep it. Open "View Applications" > "New".
   On the "Details" tab:

   | Field | Value |
   |---|---|
   | "Application Name" | `Inscora` |
   | "Active" | ticked |
   | "Authentication Method" | "Client ID and Secret (Services)" |
   | "Login Type" | "Agent" |
   | "Agent to log in as" | `Inscora` |

   Choosing the authentication method generates "Client ID" and "Client Secret" at
   once. The secret is shown as plain text beside its label, not in an input, and is
   masked once the application is saved. Do not save yet.
3. **Carry the secret.** Take it as "Secrets" in the operating rules says: click
   "Copy" beside "Client Secret", go to the Inscora tab, and paste into
   "Client secret". **Do not click "Connect" yet.** A HaloPSA client secret is 32
   characters.
4. **Fill the rest of the Inscora panel**, still without submitting:

   | Inscora field | Value |
   |---|---|
   | "HaloPSA instance" | for `acme.halopsa.com` enter `acme`; for any other hostname (for example `acme.usehalo.com`) enter the full hostname, without `https://` |
   | "Client ID" | the application's "Client ID" |
   | "Tenant" | from step 2 |

5. **Finish the application.** Back in HaloPSA, on the "Permissions" tab tick
   `read:customers` and nothing else, unticking `all` or anything pre-selected. Click
   "Save". **Check:** the application is listed with "Client ID and Secret (Services)"
   and agent `Inscora`; reopen it and confirm "Permissions" shows only
   `read:customers`.
6. **Connect.** In the Inscora tab, check the fields still hold what you entered,
   then click "Connect".

Outcomes:

- **Success:** HaloPSA appears under "Configured Integrations" with `ACTIVE`.
- **Missing permission** (Inscora names it "Customers Read"): `read:customers` is
  ticked, so the role is too narrow for this HaloPSA version. Do not widen it by
  guesswork. Hand over with the choices "Give the agent an existing role that can read
  clients" (name the narrowest one you can find by its "Clients Access Level") and
  "Stop".
- **Rejected:** confirm the application is "Active" and uses "Client ID and Secret
  (Services)", and re-read the tenant and instance. If those are right, the secret did
  not carry over: click "Generate" on the application, carry the new secret across,
  save, and retry.

### 5. Report

Follow "Final report" in the operating rules. Next step for the user: "Clients" >
"Import Clients" > "HaloPSA" tab. Mention that most HaloPSA clients show as `WARNING`
in the preview because HaloPSA's client list has no website, and that leaving "Monitor
Insurability" on lets Inscora read the website during import.
