---
name: setup-ncentral
description: >
  Connect N-able N-central to Inscora for an MSP by driving the user's own browser: create
  a read-only role, an access group and an API-only user in N-central, generate its JSON
  Web Token, then enter it in Inscora and verify the connection. Use when the user asks to
  set up, connect, enable or configure the N-central / N-able N-central / N-able RMM
  integration in Inscora, or runs `/setup-ncentral`. Do not use for N-able N-sight or MSP
  Manager, to link clients to N-central customers, or to rotate an existing token.
---

# Set up the N-able N-central integration

The user signs in to N-central and to Inscora. You do the rest in their browser.

Read `<path-to-skill>/references/operating-rules.md` and
`<path-to-skill>/references/inscora-app.md` before anything else. They are part of this
skill.

Manual guide, for current screenshots and as the hand-off when you must stop:
<https://help.inscora.com/en/article/n-central-rmm-credentials> and
<https://help.inscora.com/en/article/n-central-rmm-setup>.

## Inputs

- `inscora-url` (optional): base URL of the Inscora MSP app. See `inscora-app.md`.

## What exists at the end

| Where | What |
|---|---|
| N-central | Role `Inscora API Read-Only`: "Devices" > "Devices View" > "All Devices" = "Read Only", every other permission "None" |
| N-central | Access group `Inscora_ALL`, by customers, covering every customer, with "Propagate to all new Customers/Sites" ticked |
| N-central | User `Inscora API`, "API-Only User", holding only that role and that access group, without two-factor authentication |
| N-central | One JSON Web Token for that user |
| Inscora | N-able N-central under "Configured Integrations", `ACTIVE` |

## Workflow

### 1. Preflight (read only)

1. **Inscora.** Open the Integrations page. If N-able N-central is already under
   "Configured Integrations", run its test; if it passes, report and stop. Generating a
   token for a connection that works would break it, because a new token invalidates
   the previous one.
2. **N-central sign-in.** An N-central server's address is different for every
   provider (`ncod<number>.n-able.com`, or a name the provider chose) and cannot be
   worked out or looked up. Do not guess one and do not open N-able's website. In the
   first hand-over, ask for it as a typed answer: "the address you open N-central
   at". When the user gives it, open it in a new tab of your own and ask them to sign
   in there. The **Server URL** is the host of the signed-in N-central tab, for
   example `ncod123.n-able.com`.
3. **Hosted server only.** Inscora accepts a server whose host ends in `.n-able.com`.
   If the host is anything else (an on-premises server), stop now: Inscora cannot
   connect to it.
4. **Role.** Open "Administration" > "User Management". If "Roles", "Access Groups" and
   "Users" are not all available, the account is not an N-central administrator: stop.
5. **Version.** "Help" > "Version Information". Note the version. Below `2025.3.1.9`
   N-central does not report when each device last checked in; setup still works, and
   the report must say that Inscora cannot tell whether devices report regularly.
6. **Existing objects.** Look for the role `Inscora API Read-Only`, the access group
   `Inscora_ALL`, and a user named `Inscora API`. Follow "What already exists" in the operating rules: by default create a new set
   under the next free name and leave these untouched.
   An existing user's token may be in use by another Inscora connection, and a new
   token on it would cut that connection off.
7. **Login name.** N-central wants an email address as the user's "Login Name", unique
   on the server, and the mailbox should belong to the MSP. Take the signed-in user's
   own login address and insert `+inscora-api` before the `@`
   (`alex@msp.example` becomes `alex+inscora-api@msp.example`). Name it in the plan so
   the user can ask for a different one.
8. **Customers.** Count the customers the access group will cover and give the number
   in the plan. The default is every customer.
9. Post the plan and wait for the go-ahead. Include that the API user gets a password
   nobody will use, and that N-central expires it after 90 days by default (see the
   report).

### 2. Create the role

"Administration" > "User Management" > "Roles" > "Create Role".

| Field | Value |
|---|---|
| "Name" | `Inscora API Read-Only` |
| "Description" | `Read-only access to devices for the Inscora API integration user` |
| "Devices" > "Devices View" > "All Devices" | "Read Only" |
| every other permission, in every section | "None" |

A new role can start with permissions already set. Go through every section of the
"Permissions" tab and set anything that is not "None" back to "None", apart from
"All Devices". Click "Save".

**Check:** reopen the role; "All Devices" reads "Read Only" and no other permission is
set.

### 3. Create the access group

"User Management" > "Access Groups" > "Add" > the access group **by customers**
("Create Access Group - By Customers").

| Field | Value |
|---|---|
| "Name" | `Inscora_ALL` |
| "Propagate to all new Customers/Sites" | ticked |
| "Customer/Sites" | every customer ticked |

Click "Save". **Check:** the group is listed and reopening it shows the propagate
option ticked and every customer selected.

### 4. Create the API-only user

"User Management" > "Users" > "Create User".

| Field | Value |
|---|---|
| "First Name" / "Last Name" | `Inscora` / `API` |
| "Login Name" | the address from preflight |
| "Customer" | the MSP's own organization, the first entry of the list |
| "Description" | `Inscora API - read-only integration user` |
| "Password" | a random password of at least 24 characters with upper case, lower case, digits and symbols |

Generate the API-only user's password and enter it only in the N-central Create
User password field(s). Do not make the password up: text you compose is not random.
Where you can run a script on the page, take it from the browser's generator and
type the result, for example
`btoa(String.fromCharCode(...crypto.getRandomValues(new Uint8Array(24))))` followed by
a symbol and a digit to satisfy N-central's rules. Inscora receives the JWT from step 5. If your assistant does
not let you type into a password field, hand over for that one field: ask the user to
type any strong password there, and say that nobody needs to remember it.

Then, before saving:

1. "Roles" tab > "Assign Roles": tick `Inscora API Read-Only` **only** > "Assign".
   Remove any role N-central pre-assigned.
2. "Access Groups" tab > "Assign Access Groups": tick `Inscora_ALL` only > "Assign".
3. "API Access" tab: tick "API-Only User".
4. Two-factor authentication must be off **for this user**. An API-only user connects
   with the form's "MFA Not Required" box left unticked, so leave the two-factor
   settings as the form presents them. Do not change any
   server-wide or customer-wide two-factor policy; if a policy forces two-factor on
   this user, stop.

Click "Save". **Check:** the user is listed under "Users".

### 5. Generate the token

The token can only be generated on a saved user. Open `Inscora API` again from
"Users" > "API Access" tab > "Generate JSON Web Token".

N-central shows the token once, in a "Generated JWT (JSON Web Token)" dialog with a
"Copy Token" button. Take it as "Secrets" in the operating rules says: "Copy Token",
then paste into Inscora (step 6), and leave the dialog open until Inscora has accepted
the connection. The token is one unbroken string of a few hundred characters with
exactly two dots (three segments); if what landed in Inscora does not have that shape,
generate again.

### 6. Connect in Inscora

Click the "N-able N-central" tile under "RMM". In the "Connect N-able N-central" panel:

| Inscora field | Value |
|---|---|
| "Server URL" | the host of the N-central tab, for example `ncod123.n-able.com` |
| "API token" | the token from step 5 |

Click "Connect".

- **Success:** N-able N-central appears under "Configured Integrations" with `ACTIVE`.
- **A message under "Server URL":** the host is not an N-able-hosted address. Re-read it
  from the N-central tab; if it does not end in `.n-able.com`, stop.
- **Rejected:** check in N-central that the user is an "API-Only User" and has no
  two-factor authentication. If both hold, the token was misread: generate a new one
  (step 5) and retry.

### 7. Report

Follow "Final report" in the operating rules, and add:

- the login name of the API user and the number of customers its access group covers;
- that N-central expires the API user's password after 90 days by default, and that
  the API stops answering once it has expired, so someone must set a new password on
  `Inscora API` before then;
- that generating a new token for this user invalidates the one Inscora holds;
- the version note from preflight, when it applies.

Next step for the user: on the N-able N-central page in Inscora, click "Activate" on
each client and choose its N-central customer.
