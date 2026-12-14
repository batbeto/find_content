---
name: "seguro"
description: "27-point security review for every web app: use whenever creating an app, before publishing, or when asked for /seguro, a security review or to make the app secure."
---

# /seguro: 27 security requests before publishing the app

General rule: when creating any app, follow these 27 points from the start; before publishing, run the full review below.

You will review the app in this folder (or only the part the person points to: $ARGUMENTS) before it goes to production.
Check the 27 points below one by one, fix what can be fixed in the code, try to break into the app in a local
environment and deliver a report. Talk to the person and write the report in Brazilian Portuguese.

No review makes an app 100% secure. This one checks the basics almost everyone forgets. Say so in the report.

## Guardrails (valid from start to finish)

1. **Delete nothing and publish nothing without asking.** No deploy, commit, push, `git reset`, history rewrite,
   deleting files or folders, dropping a database or changing real data without the person's "pode" at that moment.
2. **Never show a whole secret.** In the report and the chat show only the beginning (`sk_live_51Ab...`) and where it is.
   Do not copy `.env` values anywhere.
3. **Send no code or secret to outside services.** No pasting keys into test sites, no uploading the project to online
   scanners.
4. **Attack only what is yours and local.** The break-in attempt (item 27) runs on `localhost` or a preview of the
   project itself, never in production with real data, never on third-party domains, never with volume that takes something down.
5. **Installing tools requires asking.** You may use what the project already has (`npm audit`, `git`, `curl`). To install
   something new (gitleaks, depcheck), ask first.
6. **Big changes become proposals.** Replacing the login system, moving the database or rewriting authentication: describe
   the plan and wait for the OK. Small reversible fixes (a header, a validation, a per-user filter) you may do.
7. **Anything needing a dashboard stays with the person.** Revoking a key, enabling a rule in the database dashboard, changing a
   hosting variable: you write the step-by-step, they click.

## Step 0: know the project before touching it

1. If it is a Git repository, run `git status`. With unsaved changes, warn and suggest a new branch before fixing.
2. Find the stack by reading files, without running anything: `package.json` (or `requirements.txt`, `composer.json`...),
   framework (Next, Astro, Vite, Remix, Laravel, Django...), database and login (Supabase, Firebase, Prisma, Auth.js, Clerk...),
   hosting (`vercel.json`, `netlify.toml`, Dockerfile) and payments (Stripe, Mercado Pago, Asaas...).
3. Separate what runs on the **server** (API routes, server actions, functions, middleware) from what goes to the **browser**
   (client components, `public/`, the bundle). Half of the problems live on that border.
4. List the names of the environment variables used (`process.env.`, `import.meta.env.`), never the values.
5. Items that do not exist in the app (no upload, no payment) are "não se aplica" with a one-line reason.

## The 27 points

### Login and session

**1. Truly secure login.** Prefer a trusted provider's login (Supabase Auth, Firebase Auth, Auth.js, Clerk) to a
hand-made one. Check: the password is never compared in the browser; the session is checked on the server on every
protected route (middleware or in the route itself), not just by hiding buttons; the error message does not reveal whether
the e-mail exists ("e-mail ou senha incorretos"); the session token expires.

**2. No API key in the browser.** Search client code and what ships to `public/` for: `sk_`, `sk_live`,
`service_role`, `AKIA`, `-----BEGIN`, `secret`, `private_key`, `api_key`, `token`. Look for secret variables with a public
prefix (`NEXT_PUBLIC_`, `VITE_`, `PUBLIC_`, `EXPO_PUBLIC_`, `REACT_APP_`). Calls to paid APIs (AI, e-mail, SMS) made
straight from the browser move to a server route. Keys that are public by nature (Supabase `anon`, Firebase config,
Stripe `pk_`) may stay in the browser **as long as the database is locked** (item 3). If the project has a build, run it and
search the same patterns in the output folder (`dist/`, `.next/static/`, `build/`).

**3. Locked database: each user reads only their own data.**
- Supabase: RLS on **every** table, with a policy comparing the row owner to `auth.uid()`. A table without RLS
  with the `anon` key in the browser is an open database.
- Firebase: no `allow read, write: if true` and no rule that only checks `request.auth != null`; compare the owner
  (`request.auth.uid == resource.data.dono`).
- Own API: every query filters by the session user. Never trust an id coming from the browser (`/pedidos/123`
  must check that order 123 belongs to the requester).
- Database admin key (`service_role`, service account) only on the server.

**4. HTTPS required.** Does the hosting force HTTPS and redirect `http://`? Does no page resource load over
`http://` (image, script, API)? HSTS is item 12.

**5. Passwords only hashed.** If the app stores passwords: argon2id or bcrypt (cost 12 or more). Never md5, sha1 or plain sha256,
never reversible encryption, never a password in logs. If the login provider stores it, note "provider" and move on.

**6. Every form validated on the server.** Every API route or server action input goes through a schema (zod,
valibot, yup, pydantic...) with type, range and size. Browser validation is comfort, not protection. Mental test:
quantity `-3`, 1 MB of text, e-mail without @, a field that should not exist (`role: "admin"`).

**7. XSS protection.** Look for `innerHTML`, `dangerouslySetInnerHTML`, `v-html`, `set:html`, `{@html}` and `eval`
with user content. If user HTML or markdown must be rendered, pass it through a sanitiser (DOMPurify).
User-uploaded SVG also carries scripts.

**8. Suspicious login logged, with alerts.** Login failures are logged (account, IP, time; never the password).
Several failures in a row, or a login from a strange place, trigger an alert (e-mail, Slack, dashboard). Many providers already do this:
check it is on and say where.

**9. Admin area locked by role.** The role lives on the server (profiles table, custom claims) and is checked on the
server on **every** admin route and action. Never accept a role from the browser (localStorage, hidden field, query
string). Non-admins get 403.

**10. Rate limiting.** Login, sign-up, password recovery and public API are limited per IP and per account (e.g.
5 login attempts per minute), answering 429. Use what the stack offers (middleware, Upstash Ratelimit, hosting
firewall rules).

**11. CORS only for your domain.** `Access-Control-Allow-Origin` lists the app's domains. Never `*` together with cookies
or credentials. Check the preview domains too.

**12. Security headers.** `Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options: DENY` (or
`frame-ancestors` in the CSP), `X-Content-Type-Options: nosniff`, `Referrer-Policy` and `Permissions-Policy`. Where: `headers()`
in `next.config`, `vercel.json`, Netlify `_headers`, middleware. Apps with many third-party scripts: start the CSP as
`Content-Security-Policy-Report-Only` and tell the person.

**13. Protected session cookie.** `HttpOnly`, `Secure`, `SameSite=Lax` (or `Strict`), defined expiry. A session token
in `localStorage` is exposed to any XSS: move it to a cookie if possible.

**14. CSRF protection.** If the session travels in a cookie, every state-changing action (POST, PUT, PATCH, DELETE) checks a
CSRF token or the `Origin` header. Nothing changes state on a GET.

**15. Expiring password reset link.** Long random token (32 bytes or more), stored hashed, single use,
expires in 15 to 60 minutes and dies when the password changes. The screen answers the same if the e-mail does not exist.

### Files, payments and errors

**16. Uploads limited by type and size.** The server checks the type by content (not just extension), the maximum
size, and generates the file name. Files go to a bucket with rules or a folder outside the public one, and are never executed. SVG,
HTML and executables stay out unless there is a strong reason.

**17. Price and payment checked on the server.** The total is computed on the server from the product id and the database.
Never accept price, discount or shipping from the browser. Coupons are validated on the server.

**18. Payment notice (webhook) only with a valid signature.** The webhook route checks the signature with the provider's
secret (Stripe `constructEvent`, Mercado Pago `x-signature`...), using the raw body, and rejects anything without it.
Before releasing the product, confirm the payment by querying the provider's API. The same notice arriving twice does not
release twice.

**19. Debug mode off in production.** No stack trace, query or file path in error responses: the screen
says "algo deu errado" and the detail goes to the internal log. Public source maps off (or only sent to the error service).
Test routes, seeds and `console.log` with sensitive data are removed.

### Configuration, dependencies and secrets

**20. Environment variables checked.** Nothing secret with a public prefix (item 2). `.env*` is in `.gitignore`.
There is a `.env.example` with names only. Production has every variable the code uses (list the missing ones).

**21. Vulnerable dependencies updated.** Run `npm audit` (or `pnpm audit`, `yarn npm audit`, `pip-audit`).
Update high and critical ones. Major-version updates: run build and tests afterwards. No
`npm audit fix --force` without asking.

**22. Unused packages removed.** List packages nothing imports (code search, or `npx depcheck`/`npx knip` with
the person's OK). Show the list and remove only after the "pode"; run the build afterwards.

**23. No exposed files.** Search `public/`, `static/`, `dist/` and the root of what gets deployed for: `.env`,
`.git`, `.sql`, `.zip`, `.bak`, `dump`, `.pem` keys. With the app running locally, `curl -I http://localhost:<port>/.env`
and `/.git/config` must return 404.

**24. Git history scanned for leaked keys.** Secret files ever committed:
`git log --all --full-history -- "*.env*"`. Key patterns across the whole history: `git log -p --all` filtered by the
patterns of item 2 (or gitleaks, if the person allows installing it). A deleted commit does not un-leak: whatever is in the history of a
public repository has already leaked.

**25. Found a leaked key? Revoke and rotate now.** For each key found, write the steps: revoke in the
provider's dashboard, generate a new one, replace it in hosting and the local `.env`, redeploy. The person does it (guardrail 7). Cleaning the
Git history rewrites everything: only with explicit OK, and only after the key is revoked.

**26. Full security review.** In Claude Code, run `/security-review` on the changes. Otherwise
review by hand: authentication, authorisation, injection (SQL, OS commands), SSRF (the server fetching a URL the user
sends), file paths built from user input and business rules that can be skipped.

**27. Finally, try to break in yourself.** With the app running on `localhost` (or a preview of the project itself), try the
following and record each result:
- open the admin route without login and as a regular user;
- read and edit another user's resource by changing the id in the URL or body;
- send an order with a tampered price;
- send a fake webhook without a signature;
- make a request with `Origin: https://site-estranho.com`;
- upload an `.exe`, a huge file and an SVG with `<script>`;
- save `<script>alert(1)</script>` in a text field and see if it runs;
- get the password wrong 10 times in a row;
- request `/.env` and `/.git/config`;
- send a negative number, giant text and a non-existent field in a form.

## The report

Deliver it in Brazilian Portuguese, in this order:

1. **Three-line summary:** how many points passed, how many were fixed, how many remain open.
2. **Table of the 27:** number, point, status (`ok`, `corrigido`, `em aberto`, `não se aplica`), where (file and
   line) and a short note.
3. **Break-in attempts (item 27):** each attempt, what you expected and what happened.
4. **What you need to do:** what only the person can do (revoke keys, enable dashboard rules, hosting variables,
   publish), in numbered steps.
5. **Changed files**, one line on why for each. Nothing was committed or published.
6. **What this review does not cover:** account settings (2FA on GitHub, hosting and domain), servers and
   infrastructure, flaws in third-party services, social engineering. And the sentence: no review makes an app 100%
   secure ("nenhuma revisão deixa um app 100% seguro").