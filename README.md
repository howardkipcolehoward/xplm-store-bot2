# XPLM Ai STORE — Telegram Bot

Digital license/key store with Stripe payments, referral program, join-gated
access, support tickets, and order proofs posted to your orders channel.

## ⚠️ First step — rotate your bot token

The token you had was pasted into a chat, so treat it as burned:
1. Open @BotFather → `/revoke` → select `Xplmaibot` → get a new token.
2. Put the NEW token in `.env` (never in code, never committed).

## Setup

1. `python -m venv venv && source venv/bin/activate`
2. `pip install -r requirements.txt`
3. Copy `.env.example` → `.env` and fill in real values:
   - `BOT_TOKEN` — new token from BotFather
   - `MAIN_CHANNEL_ID` / `ORDERS_CHANNEL_ID` — already have these
   - `DATABASE_URL` — Railway Postgres plugin gives you this
   - `STRIPE_SECRET_KEY` / `STRIPE_WEBHOOK_SECRET` — from Stripe dashboard
   - `ADMIN_IDS` — comma separated Telegram user IDs allowed to run admin commands
   - `PUBLIC_BASE_URL` — your Railway app URL once deployed
   - `WEBHOOK_SECRET_PATH` — any long random string, keeps your webhook endpoint private

4. **Bot must be admin** in both `@xplmstore` and `@xplmorders` so it can
   check membership and post order proofs.

5. Create tables: `python create_tables.py`

## Deploy to Railway

1. Push this folder to a GitHub repo, connect it in Railway.
2. Add a PostgreSQL plugin — Railway auto-injects `DATABASE_URL` (adjust to
   `postgresql+asyncpg://` prefix if needed).
3. Set all `.env` values as Railway environment variables (never in code).
4. Add a Stripe webhook endpoint pointing to:
   `https://<your-app>.up.railway.app/stripe/webhook` — subscribe to
   `checkout.session.completed`. Copy the signing secret into
   `STRIPE_WEBHOOK_SECRET`.
5. Deploy. On startup the bot auto-registers its Telegram webhook.

## Admin commands (DM the bot as an admin ID)

- `/addproduct Name | Description | Category | Price`
- `/addstock <product_id> key1,key2,key3`
- `/stats`
- `/reply <ticket_id> <message>`
- `/testimonial <text>` — posts a testimonial to the orders/proofs channel

## What's built vs. what's next

Built: full menu UI, join-gate synced to both channels, product catalog,
Stripe checkout + webhook delivery, license key stock, referral tracking
and crediting, support tickets, order history, bot status, auto proofs
(success ✅ / failure ❌) posted to the orders channel, admin stock/product/stat
commands.

Worth adding next: broadcast-to-all-users command, low-stock alerts,
multi-currency display, refund handling, rate limiting on `/start`.
