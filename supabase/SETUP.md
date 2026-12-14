# Setting up Loops accounts (Supabase)

This turns on "Sign in" so saved trips, favorites and campsite watches follow you between phone and laptop. It takes about 15 minutes, all in the Supabase and Google/GitHub dashboards. Never paste the **secret** (service_role) key anywhere in the site or in chat. The site only uses the **publishable** key, which is safe to be public.

## 1. Find your Project URL

1. Open https://supabase.com/dashboard and pick your project (create one if you haven't: any name, region **West US**, keep the database password somewhere safe).
2. Click **Connect** at the top of the project, or go to **Project Settings → Data API** (older dashboards: **Project Settings → API**).
3. Copy the **Project URL**. It looks like `https://abcdefghijklmnop.supabase.co`.
4. Send that URL back in chat. It is not secret. The publishable key (`sb_publishable_…`) is already in hand.

## 2. Create the tables

1. In the left sidebar open **SQL Editor → New query**.
2. Open `supabase/schema.sql` from this repo, copy all of it, paste it in, and click **Run**.
3. You should see "Success. No rows returned". Running it again later is safe.
4. Check **Table Editor**: you should now have `profiles`, `trips`, `favorites` and `watches`, each with a green "RLS enabled" tag.

## 3. Site URL and redirect

**Authentication → URL Configuration**:

- **Site URL**: `https://teamfantasygriefers-beep.github.io/Van-Loops/`
- **Redirect URLs** → Add URL, one at a time:
  - `https://teamfantasygriefers-beep.github.io/Van-Loops/`
  - `https://teamfantasygriefers-beep.github.io/Van-Loops/**`
  - `http://localhost:8000/**` (only if you test locally)

## 4. Email sign-in links

**Authentication → Sign In / Providers → Email** is on by default. Leave "Confirm email" on.
The built-in mailer only sends a few emails per hour. That's fine for the family; before inviting lots of people, add an SMTP sender under **Authentication → Emails → SMTP Settings** (Resend or Postmark have free tiers).

Optional: under **Authentication → Emails → Templates → Magic Link**, change the subject to "Your Loops sign-in link".

## 5. GitHub sign-in

1. On GitHub: **Settings → Developer settings → OAuth Apps → New OAuth App** (https://github.com/settings/developers).
   - Application name: `Loops`
   - Homepage URL: `https://teamfantasygriefers-beep.github.io/Van-Loops/`
   - Authorization callback URL: `https://<your-project-ref>.supabase.co/auth/v1/callback` (Supabase shows this exact URL on the GitHub provider page; copy it from there)
2. Click **Register application**, then **Generate a new client secret**.
3. In Supabase: **Authentication → Sign In / Providers → GitHub**, turn it on, paste the **Client ID** and **Client Secret**, Save.
   Type these into the dashboards yourself; don't share them in chat.

## 6. Google sign-in

1. Go to https://console.cloud.google.com → create a project called `Loops`.
2. **APIs & Services → OAuth consent screen** (or **Google Auth Platform → Branding**): User type **External**, app name `Loops`, your email for support and developer contact. Under **Authorized domains** add `supabase.co` and `github.io`. Publish the app (Audience → Publish) so people other than you can sign in.
3. **Clients** (or **Credentials → Create credentials → OAuth client ID**): type **Web application**.
   - Authorized JavaScript origins: `https://teamfantasygriefers-beep.github.io`
   - Authorized redirect URIs: `https://<your-project-ref>.supabase.co/auth/v1/callback`
4. Copy the **Client ID** and **Client secret** into Supabase: **Authentication → Sign In / Providers → Google**, turn it on, Save.

## 7. Turn it on in the site

Once the Project URL is known, this line goes in the site (before `supabase/auth.js` loads):

```html
<script>window.LOOPS_SUPABASE = { url: 'https://<your-project-ref>.supabase.co', key: 'sb_publishable_pLFxCYhM5xBmDQ2zy7tkMw_qn1_uVgq' };</script>
<script type="module" src="supabase/auth.js"></script>
```

Without that line the site behaves exactly as it does today (no Sign in button).

## 8. Try it

1. Open the site, click **Sign in**, pick Google, GitHub or email.
2. After coming back you should see your first name on the button.
3. Save a trip in **Build a route**, then open the site on your phone, sign in with the same account: the trip is there.
4. In Supabase **Table Editor → trips** you'll see the row.

## What's stored

| Table | What | Who can read it |
|---|---|---|
| profiles | name, home/start point, rig length, vehicle, small preferences | only you |
| trips | trips saved in Build a route | only you, unless you share one (then anyone with its link) |
| favorites | starred campgrounds | only you |
| watches | campsite alert requests (dates, sites, email) | only you; the alert checker reads them later with a server key |

Deleting a user under **Authentication → Users** deletes all of their rows.
