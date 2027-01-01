# Lead response agent (n8n + Retell + Airtable)

Three n8n workflows that take a new lead, call them with an AI voice agent, and run an email follow-up sequence.

## The three workflows

1. **01-new-lead-inbox**: a webhook receives a lead (name, email, phone). It creates or updates an Airtable record with status "New", then triggers the Call Starter workflow.
2. **02-call-starter**: sends a request to the Retell `create-phone-call` API with the agent ID, the lead's phone number and the lead's name.
3. **03-calls-result-processor**: a webhook receives Retell's end-of-call data. If the call ended with a booked meeting, the lead is marked "Closed" and emailed a booking link. Otherwise the lead is marked "Retell Call Done" and goes through up to three follow-up emails spaced two days apart, and is marked "Cold" at the end.

## Tools

n8n, Retell AI (voice agent), Airtable (CRM), Gmail.

## Setup

Import the three JSON files into n8n, then create your own credentials for Airtable and Gmail and replace the `REDACTED_*` values (Retell API key, agent ID, from-number, Airtable base and table IDs, webhook IDs, booking link). All secrets and personal identifiers have been removed from these exports.

## Status

This is a prototype and has not been tested end to end. Known issues in these exports:

- In 01, the lead's name is mapped from the Status field instead of Name, and the phone field is removed from the input passed to 02, so the call has no number to dial.
- In 01, the Airtable upsert matches on the read-only `id` field, so the same lead submitted twice creates two records and would trigger two calls. It should match on email or phone. This is the same double-processing problem as in the `sms-dedupe` service in this repo.
- In 02, the end-of-call webhook points to a local test URL that Retell's servers cannot reach. It needs a public production URL. The record ID and email are also not passed to Retell, so 03 cannot tell which Airtable record to update.
- In 03, the three follow-up email nodes and the third wait node are not configured yet.
