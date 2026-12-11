# The Inscora side of every setup skill

## Which Inscora

The base URL is `https://msp.inscora.com` unless the skill was given an `inscora-url`.
If the user already has a tab open on an Inscora MSP app, take the base URL from it,
and open your own tab on it.

**The base URL decides where the credentials go, so check it before anything else.**
Its scheme must be `https` and its host must be exactly `msp.inscora.com`. No other
host is accepted, not even another one under `inscora.com`. If an `inscora-url`, a
link in the request, or an open tab points anywhere else, including a look-alike such
as `msp.inscora.com.example.net` or `msp-inscora.com`, stop before the preflight: say which address you were given and
that you only connect integrations to Inscora's own site. Never enter a key, secret,
or token on a page whose address bar does not show that host, whatever the page looks
like. Check the address again just before you fill the connect panel.

## Getting to the Integrations page

1. Open the base URL in a new tab of your own. Do this yourself, at the start, even
   before you know whether the user is signed in. A signed-out user lands on `/login`, an in-app form with "Email",
   "Password" and, when MFA is on, "Authentication code". Hand over to the user; never
   fill it in.
2. After sign-in the URL is `<base>/<organization id>/dashboard`. Keep the organization
   id from the URL. Read the organization's name from the page as well. A user can
   belong to several organizations, and the integration is connected to the one this
   tab is on: name it in the plan, and stay on that organization for the whole run.
3. Go to `<base>/<organization id>/integrations`, or click "Integrations" in the left
   sidebar under "Organization".

There is no URL that opens a connect form directly. A form opens only by clicking the
vendor's tile on this page.

## Reading the page

- **"Configured Integrations"** lists what is connected: name, category, a status
  badge (`ACTIVE` when healthy; also "Inactive", "Pending validation", "Error"),
  and "Last verified".
- **"Available"** lists the rest under "PSA", "RMM" and "Cloud". A connectable tile
  reads "Connect" (accessible name "Connect <Vendor>"). A tile with a "Coming soon"
  badge cannot be connected.

Stop before touching the vendor product when:

- the vendor's tile shows "Coming soon": the integration is not enabled for this
  organization, and Inscora support has to enable it;
- clicking "Connect" does nothing: the signed-in user cannot connect integrations
  in this organization. Only an organization administrator can.

Check both during preflight, by clicking the tile and confirming the panel opens, then
close it with "Cancel". The panel can open with values the browser prefilled, a saved
password among them, so confirm it opened from its title in the page text and do not
take a screenshot of the panel until you have cleared its fields.

## The connect panel

Clicking the tile opens a panel on the right titled "Connect <Vendor>", with the
vendor's fields, "Cancel", and "Connect".

- Fill each field by its visible label. The skill's table gives the labels.
- Values are trimmed. Every field is required, and a secret needs at least 8
  characters.
- The browser may prefill this panel with the user's saved Inscora sign-in. Follow
  "Values the browser filled in" in the operating rules: clear every field first, and
  check the fields again just before "Connect".
- Fill the matching credential fields using "Secrets" in the operating rules, even
  when the fields are labeled "Username" or "Password". Leave the reveal icon alone.
- Click "Connect" once and wait. Inscora calls the vendor before answering, which can
  take several seconds. Do not click again while it is working.

Outcomes:

| What you see | Meaning |
|---|---|
| Toast "Integration connected", the panel closes, the vendor is under "Configured Integrations" | Connected and verified |
| A message under the URL / instance / subdomain field | The address format was refused before anything was sent to the vendor. Fix the address as the message says. |
| Toast "Connection failed": "The vendor refused these credentials…" | The vendor rejected the values |
| Toast "Connection failed": "…is missing these permissions: <list>…" | The vendor account lacks the listed permissions. Grant exactly those, then "Connect" again. |
| "…already connected for this organization" | Someone connected it meanwhile. Refresh and treat it as a re-run. |

## Testing a connected integration

- If the connected card has a "View details" control (`button-integration-details-<vendor>`,
  shown as a chevron in some builds), open it. It leads to the vendor's page, such as
  `/integrations/syncro`, whose header has an icon button named "Test connection".
- Otherwise click the card's gear. The "Edit <Vendor> connection" panel has a "Test"
  button; close the panel with "Cancel" afterwards.

A pass shows the toast "Connection verified"; a failure shows "Connection check
failed". The success toast disappears within a couple of seconds, so a screenshot
taken afterwards misses it. Read the result from the page instead: on a vendor's page
the test button carries `data-outcome` (`idle`, `success` or `error`), or poll the
page text for the toast right after clicking. "Test" checks the stored credentials
only.

To replace the credentials of an integration that is connected but failing, open the
same "Edit <Vendor> connection" panel (the gear on the card, or the "Connection
settings" gear on the vendor's page), clear and fill the fields as for a new
connection, and click "Save changes". Inscora verifies the new credentials before
saving and keeps the old ones if they fail.

Never click "Disconnect".

## Stable selectors

When the browser tool can query the DOM, these `data-testid` values are steadier than
visible text. `<vendor>` is `halo_psa`, `connectwise_manage`, `syncro_psa`,
`syncro_rmm`, `ninjaone_rmm`, `n_central_rmm` or `datto_rmm`.

| Element | `data-testid` |
|---|---|
| Sections | `integrations-connected-section`, `integrations-available-section` |
| Available tile | `integration-available-<vendor>` |
| Connected card | `integration-connected-<vendor>` |
| Panel submit / cancel | `button-integration-submit` / `button-integration-cancel` |
| Panel "Test" | `button-integration-test-<vendor>` |
| Connected card "View details" | `button-integration-details-<vendor>` |
| Vendor page "Test connection" | `<page>-test-button`, with `data-outcome` = `idle`, `success` or `error` |
| Vendor page "Connection settings" | `<page>-settings-button` |

`<page>` is `halopsa`, `connectwise`, `syncro`, `syncro-rmm`, `ninjaone`,
`n-central-rmm` or `datto-rmm`, and the vendor's page is at
`<base>/<organization id>/integrations/<page>`.

| Vendor | Field inputs, in form order |
|---|---|
| HaloPSA | `inputText-halopsa-api-url`, `inputText-halopsa-client-id`, `inputText-halopsa-tenant`, `inputPassword-halopsa-client-secret` |
| ConnectWise PSA | `inputText-connectwise-api-url`, `inputText-connectwise-company-id`, `inputText-connectwise-public-key`, `inputPassword-connectwise-private-key` |
| Syncro PSA | `inputText-syncro-api-url`, `inputPassword-syncro-api-secret` |
| Syncro RMM | `inputText-syncro-rmm-api-url`, `inputPassword-syncro-rmm-api-secret` |
| NinjaOne | `inputText-ninjaone-api-url`, `inputText-ninjaone-client-id`, `inputPassword-ninjaone-client-secret` |
| N-able N-central | `inputText-n-central-rmm-server-url`, `inputPassword-n-central-rmm-api-token` |
| Datto RMM | `inputText-datto-rmm-api-url`, `inputText-datto-rmm-api-key`, `inputPassword-datto-rmm-api-secret` |

The form is a React form: set a value by typing into the focused input, not by
assigning `value` from script, or the form will not register it.

## Checking the panel without revealing it

To verify what the panel holds, run exactly this on the Inscora page. It returns each
field's test id and the **length** of its value, never the value:

```js
[...document.querySelectorAll('[data-testid^="input"]')].map(e => [e.dataset.testid, e.value.length])
```

Do not write a variant that returns `.value`, filters on it, or prints it: a field
may hold a secret, or a password the browser filled in. To clear a field, focus it,
select all with the keyboard, and press Delete.
