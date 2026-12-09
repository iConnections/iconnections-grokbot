<img src="assets/logo.png" alt="iConnections logo" width="96">

# Violet from iConnections

Capital introduction in Grok Bot. Violet, the iConnections assistant, helps funds find, reach, prepare for and track the right allocators, and helps allocators find, evaluate and answer the right funds, at iConnections events and year-round. It works with your own CRM and files too.

Violet answers as you, with your access. Nothing is sent or changed unless you ask for it or say yes when Violet offers.

## Install

Add this repository as a team marketplace (dashboard, **Plugins & MCPs**), install **Violet from iConnections**, then add it to your Bot under **Plugins**.

Open the plugin, connect Violet and sign in with your iConnections account. Your account must be enabled for Violet; contact your iConnections representative if sign-in succeeds but Violet reports no access.

On a Team Bot, leave the Violet connection on **Use individual accounts**. Violet answers with the access of whoever is signed in, so a shared login would show every teammate one person's iConnections data.

Team admins: if your team restricts connectors, approve `https://violet.iconnections.io/mcp` as a custom connector.

## For funds

| Stage | Skill | What it does |
| --- | --- | --- |
| Find | `new-lps` | Allocators new to iConnections, or with a fresh mandate, who fit your funds |
| Find, reach | `roadshow` | Allocators in a city who fit your fund, with outreach from your own mailbox |
| Reach | `event-outreach` | Who to request at an event, one personal request each, sent once you approve |
| Prepare | `profile-review` | Your fund profile reviewed like an adviser would, changes applied on your say-so |
| Prepare | `meeting-briefs` | Detailed briefs on everyone you are meeting, in one document |
| Prepare | `plan-my-day` | Your day at the event: meetings, sessions, lunch, travel |
| Follow through | `follow-up` | Follow-ups from your meeting notes, sent from your mailbox |
| Track | `pipeline` | Where your raise stands, who to chase, what to move |

Try: "Which new LPs fit Fund III and are going to Miami?", "Plan outreach for Global Alts New York", "I'm in London 12–14 May, who should I see?"

## For allocators

| Stage | Skill | What it does |
| --- | --- | --- |
| Find | `fund-shortlist` | Funds that fit your mandates, with evidence from their profiles and documents |
| Respond | `triage` | Requests and messages graded against your mandates; accepts, holds, polite declines and cancellations drafted for you |
| Prepare | `diligence` | Due-diligence questions specific to each fund's strategy and gaps |
| Prepare | `meeting-briefs` | Detailed briefs on every manager you are meeting, in one document |
| Prepare | `plan-my-day` | Your day at the event |
| Follow through | `follow-up` | Follow-ups after your meetings, so no manager is left waiting |
| Track | `pipeline` | Where each fund you are evaluating stands |

Try: "Which funds at Miami fit my private credit mandate?", "What should I reply to this week?", "DD questions for the managers I'm meeting tomorrow"

## Your own data

`combine` matches any iConnections list with your CRM or a spreadsheet and labels each row new, already known, in conflict, or only in your data. The other skills use your CRM or files the same way when you have them. Your CRM and files are only read; nothing is written to them unless you ask.

Relationships you want to track go into your iConnections pipelines. Violet offers to add them at the end of each workflow.

## Sending and changes

- **Email** goes out from your own connected mailbox, usually as drafts for you to send.
- **iConnections** meeting requests, replies, messages, pipelines and profile edits are made only after you approve each one, or a batch you reviewed item by item.
- **Routines** only read and draft. Anything a routine wants to send waits for your approval in chat.
- Standalone meeting requests and mandate edits are done in the iConnections app; Violet gives you the text and the link.

## Privacy

Requests go to Violet at `violet.iconnections.io` under your sign-in and are handled under the [iConnections Privacy Policy](https://iconnections.io/legal/privacy-policy/).
