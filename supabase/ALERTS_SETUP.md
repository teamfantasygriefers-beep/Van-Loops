# Turning on campsite alert emails (GitHub site)

Signed-in visitors on the GitHub site can watch campgrounds, trips and their own routes. Once an
hour a GitHub Action (`.github/workflows/alerts.yml`) reads those watches, checks Recreation.gov's
public availability (read-only: it never books, signs in or adds to a cart), and emails the owner
when a site newly opens. Until the steps below are done, the job runs and skips quietly.

Only Recreation.gov campgrounds are checked here. ReserveCalifornia and other systems show
booking links only on the site.

Never paste any of the keys below into a chat, an issue or a file in the repo. They only go
into GitHub's secret settings.

## 1. Run the alerts migration (once)

1. Supabase → **SQL Editor** → **New query**.
2. Paste the whole of `supabase/alerts.sql` and click **Run**. It should say "Success".

It adds what the checker needs to remember which sites were already open, a log of sent
alerts, and the one-click unsubscribe used by the link in every email. Running it again is safe.

## 2. Give the checker read/write access to watches

1. Supabase → **Project Settings → API Keys**.
2. Copy the **secret** key (`sb_secret_…`), or on older projects the `service_role` key.
   This key bypasses the privacy rules, so it must stay secret.
3. GitHub → the `Van-Loops` repo → **Settings → Secrets and variables → Actions → New repository secret**:
   - Name: `SUPABASE_SERVICE_ROLE_KEY`, Value: that key.

The project URL is read from the site's public config, so no `SUPABASE_URL` secret is needed
(add one only if you move to another project).

## 3. Choose how emails are sent (pick one)

### Option A: Resend (recommended, free for up to 3,000 emails a month)

1. Sign up at resend.com.
2. **Domains → Add domain** and follow the DNS steps to verify a domain you own
   (for example `alerts.yourdomain.com`). Without a verified domain Resend only delivers
   to your own sign-up address, which is fine for testing.
3. **API Keys → Create API key** with "Sending access".
4. Add the GitHub secret `RESEND_API_KEY`: the key.
5. Optional, once a domain is verified: add `ALERT_FROM` with the sender, e.g.
   `Loops alerts <alerts@yourdomain.com>`. Without it the checker sends from Resend's test
   sender `Loops <onboarding@resend.dev>`, which only delivers to your Resend sign-up address.

### Option B: a Gmail account over SMTP

1. Turn on 2-Step Verification for the Google account that will send the emails.
2. Google Account → **Security → App passwords** → create one named "Loops alerts".
3. Add GitHub secrets:
   - `SMTP_URL`: `smtps://YOUR_ADDRESS%40gmail.com:APP_PASSWORD@smtp.gmail.com:465`
     (write the `@` in the address as `%40`; remove the spaces from the app password).
   - `ALERT_FROM` (optional): `Loops <YOUR_ADDRESS@gmail.com>`.

Gmail limits personal accounts to roughly 500 emails a day, so Resend is the better choice once
other people use the site.

## 4. Test it

1. On the site, sign in, open **Campsites**, pick a Recreation.gov campground, choose
   **Watch dates** with a date range that has open sites, and save.
2. GitHub → **Actions → Campsite availability alerts → Run workflow**. Tick **dry run**
   to only log what it would send; leave it unticked to send the email.
3. The run log shows each watch (by a short id), how many sites are open, and whether an
   email went out. The log never shows addresses or keys.
4. The email has **Book this site** buttons, the ★ preferred sites first, and a
   **Stop alerts for this watch** link (it opens `/unsubscribe/` on the site).

## How it behaves

- Runs hourly at :19. A push that changes the checker runs it in dry-run mode.
- It emails only about sites that weren't open on the previous check, and at most once every
  6 hours per watch; sites that open during those 6 hours are still sent afterwards.
- Watches whose dates have passed, paused watches and watches with "Email me when a site opens"
  turned off are not emailed.
- Each email is recorded in the `alert_log` table (users can see their own rows).

## Push notifications (optional)

Alerts can also pop up as notifications on phones and computers that turn them on (Favorites and alerts tab → **Turn on**). On iPhone this works once Loops is added to the Home Screen and opened from there.

1. Run `supabase/push.sql` in the Supabase SQL Editor.
2. Open `/push-keys/` on the site, tap **Make a key**, and add it as the repository secret `VAPID_PRIVATE_KEY` (Settings → Secrets and variables → Actions). Keep it private: don't paste it anywhere else.
3. The next alerts run publishes the matching public key; the **Turn on** button then appears for signed-in users. Each alert goes to every device the watch owner turned on, as well as by email.

Optional secret `VAPID_SUBJECT`: a `mailto:` address or `https://` origin that push services can contact; it defaults to the site's origin.
