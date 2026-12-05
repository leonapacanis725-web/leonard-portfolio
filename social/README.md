# Weekly portfolio distribution

This workflow publishes one evergreen investigation highlight per week to the Mastodon account associated with the access token.

## Enable publishing

1. Create or use a Mastodon access token for the account that should publish these portfolio updates.
2. In GitHub, open **Settings → Secrets and variables → Actions**.
3. Add an Actions secret named `MASTODON_ACCESS_TOKEN`.
4. Confirm the instance URL in the workflow matches that account's Mastodon instance (default: `https://mastodon.social`).
5. The workflow is scheduled for Tuesdays at 14:30 UTC. You can also run it manually from Actions after adding the secret.

The script selects one evergreen post from `posts.json` based on the ISO week, so the same post is selected for a rerun during that week. It sends an idempotency key to reduce duplicate publication risk. No token is stored in the repository. LinkedIn is not configured because no LinkedIn API authorization was supplied; the queue can be adapted when that connection is available.

## Edit the queue

Update `posts.json` with reviewed copy and a published portfolio URL. Posts are public when published. Do not add private LIIFES details, personal data, or claims beyond the linked project evidence.
