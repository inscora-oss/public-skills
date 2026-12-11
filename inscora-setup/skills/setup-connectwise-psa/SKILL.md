---
name: setup-connectwise-psa
description: >
  Connect ConnectWise PSA (ConnectWise Manage) to Inscora for an MSP by driving the
  user's own browser: create a read-only security role, an API Member and an API key in
  ConnectWise, then enter the credentials in Inscora and verify the connection. Use when
  the user asks to set up, connect, enable or configure the ConnectWise PSA / ConnectWise
  Manage / CW Manage integration in Inscora, or runs `/setup-connectwise-psa`. Do not use
  for ConnectWise RMM or Automate, to import clients, or to rotate an existing key.
---

# Set up the ConnectWise PSA integration

The user signs in to ConnectWise PSA and to Inscora. You do the rest in their browser.

Read `<path-to-skill>/references/operating-rules.md` and
`<path-to-skill>/references/inscora-app.md` before anything else. They are part of this
skill.

Manual guide, for current screenshots and as the hand-off when you must stop:
<https://help.inscora.com/en/article/connectwise-credentials> and
<https://help.inscora.com/en/article/connectwise-setup>.

## Inputs

- `inscora-url` (optional): base URL of the Inscora MSP app. See `inscora-app.md`.

## What exists at the end

| Where | What |
|---|---|
| ConnectWise | Security role `Inscora API` with "Companies" > "Company Maintenance" "Inquire Level" = "All" and nothing else |
| ConnectWise | API Member `inscora` ("Inscora API") using that role |
| ConnectWise | One API key on that member, description `Inscora` |
| Inscora | ConnectWise PSA under "Configured Integrations", `ACTIVE` |

## Working in ConnectWise's interface

- The "System" menu opens on a click of the System icon.
- A dropdown does not open when you click its field. Click the arrow at its right
  edge ("Inquire Level", "Business Unit", "Location").
- The "Role ID" list filters as you type: type the whole role name, then read the
  selected value back.

## Workflow

### 1. Preflight (read only)

1. **Inscora.** Open the Integrations page. If ConnectWise PSA is already under
   "Configured Integrations", click "Test"; if it passes, report and stop.
2. **ConnectWise sign-in and Company ID.** Follow "Getting to the sign-in page" in the
   operating rules. Starting address: `https://na.myconnectwise.net`. Other regions
   sign in at `https://eu.myconnectwise.net` and `https://au.myconnectwise.net`;
   staging hosts and an on-premise server's own hostname are valid too. Say so when
   you hand over, so the user can switch in the tab.

   Ask for the **Company ID in that same hand-over**, as a typed answer: it is the
   company the user types on the ConnectWise sign-in screen, it is case sensitive,
   and ConnectWise does not show it anywhere once signed in. This is the one value in
   this skill you ask for. Do not go looking for it in the product, and never guess
   it or derive it from the company's name.
3. **Site URL.** The scheme and host of the signed-in tab, for example
   `https://na.myconnectwise.net`. ConnectWise's own cloud is served from
   `myconnectwise.net`. Any other host is an on-premise or partner-hosted server,
   which you cannot tell from an imitation: name it in the plan and have the user
   confirm it is theirs before you create anything.
4. **Role.** Open "System". If "Security Roles" or "Members" is not available, the
   account lacks admin access: stop.
5. **Existing objects.** Look for a security role `Inscora API` and, under "System" >
   "Members" > "API Members", a member `inscora`. Follow "What already exists" in the
   operating rules: by default create a new set under the next free name and leave
   these untouched.
6. **Location.** A new API Member needs a "Location" that has business units. Read
   the "Location" and "Business Unit" of an existing API Member if there is one,
   otherwise of the signed-in user's own member record, and keep both for step 3.
7. Post the plan and wait for the go-ahead.

### 2. Create the security role

"System" > "Security Roles" > "New Item".

- "Role ID": `Inscora API`. Save.
- In the role's security modules, expand "Companies", find "Company Maintenance", set
  its **"Inquire Level"** to "All". Leave "Add Level", "Edit Level" and "Delete Level"
  at "None", and leave every other module untouched. Click "Save".

**Check:** reopen the role; "Company Maintenance" shows Inquire = All and no other
level set.

### 3. Create the API Member

"System" > "Members" > "API Members" tab > "New Item".

| Field | Value |
|---|---|
| "Member ID" | `inscora` |
| "Member Name" | `Inscora API` |
| "Role ID" | `Inscora API` |
| "Location" | the Location noted in preflight |
| "Business Unit" | the Business Unit noted in preflight |

"Business Unit" depends on "Location": on a Location with no business units the list
is empty. If it is empty, change "Location" to one that has business units; do not
leave the field blank. ConnectWise marks other fields as required (for example level,
default territory). Give each the value the member you read in preflight has, or the
first option. Click "Save". **Check:** the member is listed on the "API Members" tab.

### 4. Create the API key

Open the `inscora` API Member > "API Keys" tab > "New Item". "Description": `Inscora`.
Click "Save". ConnectWise now shows a "Public Key" and a "Private Key", and the private
key is available only at this moment. There is no copy button, so take both **now** by
reading the page text, as "Secrets" in the operating rules says.

### 5. Connect in Inscora

Click "Connect" on the ConnectWise PSA card. In the dialog:

| Inscora field | Value |
|---|---|
| "Site URL" | scheme and host only, starting with `https://` |
| "Company ID" | exactly as found in preflight, same upper and lower case |
| "Public Key" | from step 4, no surrounding spaces |
| "Private Key" | from step 4, no surrounding spaces |

Click "Connect".

- **Success:** ConnectWise PSA appears under "Configured Integrations" with `ACTIVE`.
  Run its test as "Testing a connected integration" in `inscora-app.md` says.
- **Rejected:** check the Site URL starts with `https://` and is the host of the
  ConnectWise tab, then the Company ID's case. If both are right, the key was misread:
  delete the key you created, create a new one (step 4), and retry.

### 6. Report

Follow "Final report" in the operating rules. Next step for the user: "Clients" >
"Import Clients" > "ConnectWise" tab.
