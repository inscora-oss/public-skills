---
name: setup-syncro
description: >
  Connect Syncro to Inscora for an MSP by driving the user's own browser: create one
  custom-permission API token in Syncro, then connect Syncro PSA, Syncro RMM, or both in
  Inscora with it and verify the connection. Use when the user asks to set up, connect,
  enable or configure the Syncro / SyncroMSP / Syncro PSA / Syncro RMM integration in
  Inscora, or runs `/setup-syncro`. Do not use to import customers, to link clients to
  Syncro customers, or to rotate an existing token.
---

# Set up the Syncro integrations

Syncro is both a PSA and an RMM, and Inscora connects each separately with the same
kind of token. One token can serve both. The user signs in to Syncro and to Inscora.
You do the rest in their browser.

Read `<path-to-skill>/references/operating-rules.md` and
`<path-to-skill>/references/inscora-app.md` before anything else. They are part of this
skill.

Manual guides, for current screenshots and as the hand-off when you must stop:
<https://help.inscora.com/en/article/syncro-psa-credentials>,
<https://help.inscora.com/en/article/syncro-psa-setup>,
<https://help.inscora.com/en/article/syncro-rmm-credentials> and
<https://help.inscora.com/en/article/syncro-rmm-setup>.

## Inputs

- Scope: `psa`, `rmm`, or `both`. When no scope is given, do not assume one: run the
  preflight for both, and make the scope a choice of the go-ahead prompt ("PSA and
  RMM", "PSA only", "RMM only"), with the permissions each choice puts on the token.
- `inscora-url` (optional): base URL of the Inscora MSP app. See `inscora-app.md`.

## What exists at the end

| Where | What |
|---|---|
| Syncro | API token `Inscora`, custom permissions (below), expiring one year from today |
| Inscora | Syncro PSA and/or Syncro RMM under "Configured Integrations", `ACTIVE` |

Token permissions, and nothing beyond them:

| Scope | Permissions |
|---|---|
| `psa` | "Assets - View Details", "Assets - List/Search", "Customers - List/Search", "Customers - View Detail" |
| `rmm` or `both` | the four above plus "RMM Alerts - List" |

## Workflow

### 1. Preflight (read only)

1. **Inscora.** Open the Integrations page. For each integration in scope that is
   already under "Configured Integrations", run its test. Drop from scope those that
   pass. If nothing is left, report and stop.
2. **Syncro sign-in.** Follow "Getting to the sign-in page" in the operating rules.
   Starting address: Syncro's general sign-in page, `https://admin.syncromsp.com`,
   which asks the user for their subdomain. A "Just a moment" security check may show
   first: wait for it to clear by itself, and do not click it. Syncro is served from
   `syncromsp.com`: if the signed-in tab is on any other domain, stop. The
   **subdomain** is the first label of the signed-in tab's hostname: `acme` for
   `acme.syncromsp.com`.
3. **Role.** Open "More" > "Admin". If "Admin" is missing, or its "API" section has no
   "API Tokens", stop. Syncro only grants a token the permissions the signed-in user
   holds, so the user must be able to see customers and assets (and RMM alerts when RMM
   is in scope).
4. **Existing token.** On "API Tokens", look for a token named `Inscora`. Follow
   "What already exists" in the operating rules: by default create a new one under
   the next free name and leave the others untouched.
5. Post the plan and wait for the go-ahead. Without a given scope, the plan shows the
   token's permissions for each choice and the go-ahead prompt asks which to set up.

### 2. Create the token

"More" > "Admin" > "API" section > "API Tokens" > "New Token" (top right) >
**"Custom Permissions"** tab.

| Field | Value |
|---|---|
| "Name" | `Inscora` |
| "Expiration" | one year from today |
| Permissions | exactly the rows for the scope, from the table above |

**Expiration.** Pick the date in the calendar widget; a typed date can look accepted
and not be kept. Read the field back after choosing.

**Permissions.** Do not use a preset or tick a "select all". The checkboxes have no
useful accessible names: find each by the label text beside it (their ids follow the
pattern `api_token_permissions_customers-index`). After ticking, list **every** ticked
checkbox on the page, by script where you can, and confirm the list is exactly the
permissions for the scope, no more and no fewer.

Click "Create API Token" at the bottom of the permission list.

### 3. Check the token before using it

Syncro shows the "New Custom API Token Created" page, with the token, its owner,
"Type" and "Expires at". Stay on this page: the token is shown only here, so do not
click "Done" until every integration in scope is connected.

Check, before anything goes into Inscora:

- "Type" reads "Custom".
- "Expires at" shows the date you chose. If it is blank or reads "Indefinite", the
  date was not kept. The token would work but never expire, so do not use it: create
  another one with the date picked in the calendar, check it the same way, and revoke
  the one without an expiry, which this run created and nothing uses.
- Note the owner. The token belongs to the signed-in Syncro user and stops working if
  that user is deactivated.

**Taking the token.** The page has no copy button: the token sits in a plain text box.
Select the whole value (a triple-click does it) and copy with the keyboard, as
"Secrets" in the operating rules says, then check by script that the selection's
length is the token's (51 characters on the instance this was written against).
Copy nothing else until every integration in scope is connected: the same clipboard
value serves both.

### 4. Connect in Inscora

For each integration in scope, PSA first: click its tile ("Syncro PSA" under PSA,
"Syncro RMM" under RMM).

| Inscora field | Value |
|---|---|
| "Syncro subdomain" | the subdomain only, not the full address |
| "API Token" | the token, pasted |

Click "Connect".

- **Success:** the integration appears under "Configured Integrations" with `ACTIVE`.
- **Rejected:** check the subdomain is only the part before `.syncromsp.com`. If it
  is, the token did not carry over or lacks a permission: go back to the Syncro tab,
  which still shows it, and take it again; if the page is gone, create a new token.

When every integration in scope is connected, go back to the Syncro tab and click
"Done". **Check:** the "API Tokens" list shows the token, type "Custom", with its
expiry date.

### 5. Report

Follow "Final report" in the operating rules. Give the token's expiry date (Inscora
stops syncing on that day unless a new token is entered first) and the Syncro user who
owns the token, since deactivating that user stops it too. Next steps for the
user: import customers from the Syncro PSA page in Inscora; link clients to Syncro
customers on the Syncro RMM page ("Activate" on each client).
