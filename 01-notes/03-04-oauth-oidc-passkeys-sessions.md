# 03-04: OAuth, OpenID Connect, Passkeys & Sessions

"Sign in with Google" and "sign in with a passkey" look like conveniences, but underneath they're hashing, HMAC, digital signatures, and PKI applied to the moment you log in. This lesson covers delegated authorization (OAuth 2.0), the identity layer on top of it (OpenID Connect), passwordless login (passkeys), and what happens after login (sessions).

---

## OAuth 2.0: Delegated Authorization

**OAuth 2.0** (RFC 6749) lets an application get **limited access** to your data at another service **without ever seeing your password** there.

### The four roles

| Role | Example |
|------|---------|
| **Resource owner** | You |
| **Client** | A game that wants your friends list |
| **Authorization server** | Facebook's login and consent service |
| **Resource server** | Facebook's API holding the friends list |

### The authorization-code flow

```text
1. Request access   You click "Connect with Facebook" in the game (client).
2. Redirect         The game sends your browser to Facebook's login page.
3. Consent          You log in AT FACEBOOK and see what the game is asking for
                    (e.g. "friends list"). You allow or deny.
4. Auth code        Facebook redirects back to the game with a short-lived
                    authorization code: proof of your consent.
5. Exchange         The game's server sends the code plus its own client credentials
                    to Facebook in the background and receives an ACCESS TOKEN.
6. Use the token    The game calls Facebook's API with the token to fetch the
                    friends list, and nothing beyond the approved scope.
```

- The game **never sees your Facebook password**; it only receives a token with specific, limited **scopes**.
- Tokens can be **revoked** without changing your password.
- **PKCE** (Proof Key for Code Exchange) ties the authorization code to the app that started the flow, so a stolen code can't be redeemed by an attacker. It is required for public clients (mobile apps, single-page apps) and now recommended for every client (RFC 9700, 2025).

> [!IMPORTANT]
> OAuth was designed for **authorization** (what an app may access), **not authentication** (who you are). An access token says "the bearer may read the friends list," not "this user is Alice." Treating it as a login proof caused real vulnerabilities, which is the gap OpenID Connect fills.

---

## OpenID Connect: Authentication on Top of OAuth

**OpenID Connect (OIDC)** adds a standardized **identity layer** to OAuth 2.0.

- Alongside the access token, the identity provider issues an **ID token**: a signed statement of **who you are**.
- The ID token is a **JWT (JSON Web Token)**: three Base64URL parts `header.payload.signature`.

```text
header   {"alg":"RS256","kid":"abc123"}
payload  {"iss":"https://accounts.google.com","sub":"110248…","aud":"my-app",
          "email":"alice@example.com","iat":1765000000,"exp":1765003600,"nonce":"x7f…"}
signature  RS256 signature by Google's private key
```

The app **verifies the signature with the IdP's published public key**, then checks `iss` (issuer), `aud` (intended for this app), `exp` (not expired), and `nonce` (not replayed). This is a direct use of the digital signatures from [02-02](02-02-hmac-and-digital-signatures.md), now verifying a person's login instead of a document.

| | OAuth 2.0 | OpenID Connect |
|---|---|---|
| Question answered | "What can this app do?" | "Who is this user?" |
| Purpose | **Authorization** (delegated access) | **Authentication** (login) |
| Key artifact | Access token | **ID token** (signed JWT) + access token |
| Typical use | "Let this app read my calendar" | "Sign in with Google" |

**SAML 2.0** is the older, XML-based alternative for enterprise single sign-on (SSO); OIDC is now the default for new web and mobile apps.

---

## Passkeys & WebAuthn: Removing the Password

A **passkey** is a **public/private key pair** generated on your device (phone, laptop, or hardware key), built on the **FIDO2 / WebAuthn** standards.

```text
REGISTRATION
  device creates a key pair FOR THIS SITE ──► sends ONLY the public key ──► site stores it
  (private key stays in the device's secure hardware; unlocked by fingerprint/face/PIN)

LOGIN
  site sends a random challenge ──► browser checks the site's real domain (origin)
  ──► device signs challenge + origin with the private key ──► site verifies with public key
```

Why it's so strong:

- **No shared secret crosses the network or sits in a database.** A breach of the site leaks only public keys, which are useless to an attacker.
- **Phishing-resistant by design:** the browser binds the signature to the real domain. A pixel-perfect fake login page at `examp1e.com` gets a signature for the wrong origin, or nothing at all.
- **Immune to credential stuffing:** every site has its own key pair, so there's nothing to reuse.
- Local unlock (biometric/PIN) plus possession of the device means **two factors in one gesture**.

### Passkeys at scale

| Statistic | Source |
|-----------|--------|
| **15 billion+** online accounts able to use passkeys (Dec 2024), more than double the year before | FIDO Alliance |
| **800 million** Google accounts using passkeys; **2.5 billion+** passkey sign-ins over two years | Google |
| Sign-in success rate up about **30%**, sign-ins about **20% faster** | Google |

Passkeys don't just **add** a factor like MFA does; they **remove** the vulnerable factor entirely. This is the public-key thinking of [01-05](01-05-rsa-public-key.md), finally replacing the password itself.

---

## After Login: Session Management

Once you've authenticated, the system issues a **session token** (often in a cookie) so you don't re-authenticate on every click. That token becomes a credential in its own right.

| Threat | How a token is stolen | Defense |
|--------|----------------------|---------|
| **Session hijacking** | Malware on the device, network interception, XSS | `HttpOnly` cookies (no JavaScript access), `Secure` (HTTPS only), TLS everywhere |
| **Cross-site request forgery** | Another site triggers requests that carry your cookie | `SameSite` cookies, anti-CSRF tokens |
| **Session fixation** | Attacker plants a known session ID before login | Issue a **new** session ID at login |
| **Long-lived stolen tokens** | Token works for weeks | Short expiration, idle timeouts, re-authentication for sensitive actions |
| **Lost device** | Session stays valid | Remote revocation: "sign out of all devices" |

A perfectly secure login is meaningless if the session it creates can just be stolen afterward. (Attackers increasingly steal session cookies with infostealer malware precisely because MFA has made passwords alone less useful.)

---

## A Modern Login, End to End

```text
Path A: "Sign in with Google" ─► OAuth + OIDC redirect ─► signed ID token (JWT) ─► app verifies
Path B: Passkey               ─► device signs a fresh challenge bound to the origin ─► site verifies
            │
            ▼
   Session token issued: short-lived, HttpOnly + Secure + SameSite cookie, revocable
```

Underneath all of it: hashing, HMAC, signatures, and PKI from the last two modules.

**Building authentication the right way:** never store plaintext or fast-hashed passwords; offer MFA and steer users to apps or hardware keys over SMS; prefer passkeys for new systems; treat session tokens as sensitive credentials.

---

## Quick Reference

| Term | Meaning |
|------|---------|
| OAuth 2.0 | Delegated **authorization** via scoped access tokens |
| PKCE | Binds the auth code to the app that requested it; required for public clients, recommended for all |
| OIDC | **Authentication** layer; issues a signed **ID token** |
| JWT | `header.payload.signature`, verified with the issuer's public key |
| Passkey | Device-bound key pair (FIDO2/WebAuthn), phishing-resistant |
| Session token | Post-login credential; protect with `HttpOnly`, `Secure`, `SameSite`, short expiry |

## Common Mistakes

- Saying OAuth is an authentication protocol. OIDC adds authentication; OAuth alone is authorization.
- Believing the client app sees your password in OAuth. It never does.
- Assuming a passkey stores your biometric on the server. The biometric only unlocks the private key locally.
- Decoding a JWT and trusting it **without verifying the signature**.
- Ignoring sessions after hardening login.

---

> **Exercises:** [03 · Authentication exercises](../02-exercises/03-authentication-exe.md)

---

⬅️ Previous: [03-03: Multi-Factor Authentication & TOTP](03-03-multi-factor-authentication.md)
➡️ Next: [04-01: Threat Vocabulary, CIA, Actors & the Kill Chain](04-01-threat-landscape.md)
