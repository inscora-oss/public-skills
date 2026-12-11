---
name: setup-datto-rmm
description: >
  Connect Datto RMM to Inscora for an MSP by driving the user's own browser: turn on API
  access, create a read-only security level and a dedicated API user in Datto RMM,
  generate its API keys, then enter them in Inscora and verify the connection. Use when
  the user asks to set up, connect, enable or configure the Datto RMM / Datto / Centrastage
  integration in Inscora, or runs `/setup-datto-rmm`. Do not use for Autotask (Datto's
  PSA), to link clients to Datto sites, or to rotate existing keys.
---

# Set up the Datto RMM integration

The user signs in to Datto RMM and to Inscora, and activates one new user from an email.
You do the rest in their browser.

Read `<path-to-skill>/references/operating-rules.md` and
`<path-to-skill>/references/inscora-app.md` before anything else. They are part of this
skill.

Manual guide, for current screenshots and as the hand-off when you must stop:
<https://help.inscora.com/en/article/datto-rmm-credentials> and
<https://help.inscora.com/en/article/datto-rmm-setup>.

## Inputs

- `inscora-url` (optional): base URL of the Inscora MSP app. See `inscora-app.md`.

## What exists at the end

| Where | What |
|---|---|
| Datto RMM | "Enable API Access" on, under "Setup" > "Global Settings" |
| Datto RMM | Security level `Inscora read-only`: device visibility on every site, seven "View" permissions (below), no remote control tools |
| Datto RMM | User `Inscora Integration`, activated, holding only that security level, with "API security level" = `Inscora read-only` |
| Datto RMM | One API key pair for that user |
| Inscora | Datto RMM under "Configured Integrations", `ACTIVE` |

The seven rows set to "View"; every other row is "None":

| Section | Rows on "View" |
|---|---|
| Global | "Dashboard", "Monitor" |
| Sites | "Sites", "Devices", "Monitor", "Policies" |
| Setup | "Global Settings" |

"Dashboard" is there only because Datto RMM requires one Global view for the account
to open.

## The one step that may not be a sign-in

Datto RMM emails the new user. What the email asks depends on its address:

- **The address is new to Datto:** the email carries an activation link. Someone must
  open it, set a password and complete two-factor authentication, and the user's API
  keys do not work until then.
- **The address already has a Datto identity** (it does when it is the signed-in
  user's own): the email only says access was granted. There is no link and nothing
  to do, and the new user shows that person's name.

You cannot act on the email either way. Say in the plan and in the go-ahead prompt
which mailbox will receive it and which of the two you expect, so the user knows
whether the run will pause for them.

## Workflow

### 1. Preflight (read only)

1. **Inscora.** Open the Integrations page. If Datto RMM is already under "Configured
   Integrations", run its test; if it passes, report and stop.
2. **Datto RMM sign-in.** Follow "Getting to the sign-in page" in the operating rules.
   A Datto RMM account lives on one of six platforms (concord, merlot, pinotage,
   syrah, vidal, zinfandel) and the address cannot be worked out. Try Datto's sign-in
   page, `https://auth.datto.com/login`. If it does not show a sign-in page, or the
   user signs in and Datto RMM is not offered there, ask for the address they open
   Datto RMM at. Datto RMM is served from `datto.com` and `centrastage.net`: if the
   signed-in tab is on any other domain, stop.
3. **Role.** Open "Setup". If "Global Settings", "Security Levels" and "Users" are not
   all available, the account does not hold the Administrator security level: stop.
4. **API access.** On "Setup" > "Global Settings", under "Access Control", read
   whether "Enable API Access" is on. Do not change it yet.
5. **Existing objects.** Look for a security level `Inscora read-only` and a user
   named `Inscora Integration` or with a username starting `inscora-api`. Follow
   "What already exists" in the operating rules: by default create a new set under
   the next free name and leave these untouched. A user has one API key pair, so
   generating keys on an existing user would cut off whatever uses its current pair.
6. **Addresses for the new user.** Read the signed-in user's email address from their
   profile.
   - "Email address": that same address, so Datto's email reaches the person who is
     watching this run. It already has a Datto identity, so expect the "access
     granted" email and no activation step. Check the Users list to confirm the
     address is on an existing user.
   - "Username": `inscora-api@` followed by the domain of that address. Usernames are
     unique across every Datto RMM platform and cannot be changed later.

   Name both in the plan, exactly as you will enter them.
7. **Sites.** Count the sites. The security level will see all of them by default;
   give the number in the plan.
8. Post the plan and wait for the go-ahead. Include that "Enable API Access" will be
   switched on if it is off (it only allows API keys to exist and grants nothing by
   itself), and the activation step with the mailbox it goes to.

### 2. Turn on API access

"Setup" > "Global Settings" > "Access Control". If "Enable API Access" is off, switch
it on and click "Save". Change nothing else on this page.

### 3. Create the read-only security level

"Setup" > "Security Levels" > "Create Security Level".

| Field | Value |
|---|---|
| "Name" | `Inscora read-only` |
| "Description" | `API reads for the Inscora cyber insurability platform. No manage rights.` |

**"Device visibility".** Turn the "Sites" toggle on, click "Add Site", then "Add all".
Leave "Site Device Groups", "Device Groups" and "Site Groups" off.

**"Permissions".** A new level starts with every area on "View". For each section, set
the whole section to "None" with its top-row radio, then set back to "View" only the
rows in the table above. Leave the "Components", "ComStore", "Jobs", "Reports",
"Datto SaaS Protection" and "Microsoft 365" section toggles off.

**"Remote control tools".** Every individual tool off. Judge by the individual
switches: a section's "Toggle All" control can show as on while each tool under it is
off, and it is the tools that count.

Before saving, list every row that is not "None" and confirm the list is exactly the
seven rows of the table. Click "Create Security Level". **Check:** reopen it; the
seven rows read "View" and nothing else is granted.

### 4. Create the user and set its API security level

"Setup" > "Users" > "Create User".

| Field | Value |
|---|---|
| "Username" | from preflight |
| "Email address" | from preflight |
| "First name" / "Last name" | `Inscora` / `Integration` |
| "User status" | "Active" |
| "Deactivation" | "Never" |
| "Component level" | "Low (2)" |
| "Security Levels" | `Inscora read-only` only. Never add Administrator. |
| "Default security level" | `Inscora read-only` |

Click "Create user". **Check:** the user is listed under "Users".

Then open the new user and look at its "API" section. What must be true before
Inscora is given the keys is fixed; the order of clicks depends on what Datto RMM
shows:

| Field | Required value |
|---|---|
| "API security level" | `Inscora read-only`, **saved**. This setting, not the user's own security level, decides what the keys may do. |
| "API Components level" | "Low (2)", saved |

- **If the two fields are there before any key exists,** set them now and save the
  user. Do not click "Generate API Keys" yet.
- **If they appear only once keys exist,** leave them for step 6: generate the keys
  there, then set the two fields and save.

### 5. Activation, when the email asks for it

Open the new user and read its status.

- **Already active** (the address had a Datto identity): nothing to hand over. Say in
  one line that Datto sent an "access granted" email to the address and go on.
- **Awaiting activation:** use "Handing over to the user" for one request. Ask the
  user to open the Datto RMM email at the planned address, checking spam if needed.
  If it has an activation link, ask them to follow it within seven days, set a
  password, complete two-factor authentication, and confirm when finished. If it
  only says access was granted, ask them to report that.

  When the user replies, check the user's status again before going on. If it is
  still not active, say what the status reads and hand over again.

### 6. Generate the API keys, once

Open the Inscora tab first and click the "Datto RMM" tile under "RMM", so the
"Connect Datto RMM" panel is open and its fields are cleared.

Back on the new user's page in Datto RMM, click "Generate API Keys" **once**. Clicking
it again replaces the pair and invalidates the first. The "API" section now shows the
"API URL", the "API key" and the "API Secret Key". If the two API level fields were
not available before, set them now and save the user without leaving the page.

Either way, do not go to Inscora until "API security level" reads `Inscora read-only`
on the saved user. Generate a second pair only if Inscora then reports missing
permissions although the level is saved.

The secret key is visible only on this page, right after generation. Do not leave or
reload the page until Inscora has accepted the connection.

**Taking the values.** Transfer the API URL, API key, and API Secret Key yourself
using "Secrets". Copy individual values only with the Datto tab in front. Leave
"Copy all" alone. If a paste fails or clipboard transfer is unavailable, use the
browser's supported exact-text read and enter the value directly. The API key and
API Secret Key are 32 characters each.

### 7. Connect in Inscora

In the "Connect Datto RMM" panel:

| Inscora field | Value |
|---|---|
| "API URL" | the "API URL" Datto RMM shows, for example `https://vidal-api.centrastage.net` |
| "API Key" | the "API key" |
| "API Secret Key" | the "API Secret Key" |

Focusing one field can make the browser fill another. After typing all three, verify
the whole form by length, as `inscora-app.md` shows, and retype any field whose
length is not what you typed. Click "Connect".

- **Success:** Datto RMM appears under "Configured Integrations" with `ACTIVE`. Run
  its test as "Testing a connected integration" in `inscora-app.md` says.
- **A message under "API URL"** with a list of accepted API URLs: enter the one from
  that list that matches the platform Datto RMM showed. Never pick a platform the
  user's account is not on.
- **Rejected:** check in Datto RMM that the user is active and that its
  "API security level" is `Inscora read-only`. If both hold, a value did not carry
  over: read it again from the Datto RMM page, which still shows it.
- **Missing permissions:** compare the security level with the table above and set
  the missing row to "View". Do not add rows the table does not list.

### 8. Before you report

Confirm each of these on the page, not from memory:

- the security level is saved with exactly the seven "View" rows and no remote tool;
- the user is active and its "API security level" is saved as `Inscora read-only`;
- Inscora shows Datto RMM as `ACTIVE`, and the test of the stored credentials passed;
- what is left for the user: linking clients to their Datto sites.

### 9. Report

Follow "Final report" in the operating rules, and add:

- the new user's username and the mailbox its email goes to;
- the number of sites the security level covers, and that a site added to Datto RMM
  later must be added to the level's "Device visibility" for Inscora to see its
  devices;
- whether "Enable API Access" was switched on by this run;
- that generating new API keys for this user invalidates the pair Inscora holds.
- that neither the user nor its API keys expire by themselves.

Next step for the user: on the Datto RMM page in Inscora, click "Activate" on each
client and choose its Datto site.
