# 02 · Exercises: Hashing, Signatures & PKI

> **Notes reference:** [02-01](../01-notes/02-01-hash-functions.md) · [02-02](../01-notes/02-02-hmac-and-digital-signatures.md) · [02-03](../01-notes/02-03-pki-certificates.md) · [02-04](../01-notes/02-04-pki-failures-and-tls.md)

---

## Q1: Which hash property?

Name the property of a secure hash function each scenario relies on: **preimage resistance**, **second-preimage resistance**, **collision resistance**, or the **avalanche effect**.

1. Given only a stored password hash, an attacker can't compute a password that produces it.
2. Changing one character of a contract changes about half the bits of its hash.
3. Given a signed software release, an attacker can't craft a *different* file with the same hash.
4. An attacker can't find *any* two files with the same hash, even ones they choose freely.

**Solution**

```text
1. preimage resistance (one-way)
2. avalanche effect
3. second-preimage resistance (the first input is fixed)
4. collision resistance (attacker chooses both inputs, which is easier to attack)
```

---

## Q2: Avalanche in practice

The SHA-256 digests of `hello` and `Hello` are:

```text
hello  → 2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824
Hello  → 185f8db32271fe25f561a6fc938b2e264306ec304eda518007d1764826381969
```

1. How many bits long is a SHA-256 digest, and how many hex characters is that?
2. What does the comparison show?
3. Why can't you "decrypt" a hash to recover `hello`?

**Solution**

1. **256 bits = 64 hex characters** (each hex digit is 4 bits).
2. A one-bit change in the input (`h` = 0x68, `H` = 0x48) produced a completely unrelated digest. That's the **avalanche effect**: there's no "nearby" output to search from.
3. Hashing isn't encryption. It has **no key** and maps unlimited inputs to a fixed-size output, so information is discarded. Attackers "crack" password hashes only by **guessing** inputs and comparing outputs.

---

## Q3: The birthday bound

1. In a room of 23 people, what's the chance two share a birthday?
2. Roughly how much work does a collision attack take against an *n*-bit hash?
3. Apply that to MD5 (128-bit) and SHA-256.

**Solution**

```text
1.  P(no shared birthday) = (365/365)(364/365)…(343/365) ≈ 0.493
    P(at least one pair)  ≈ 1 − 0.493 = 0.507      (just over 50%)

2.  About 2^(n/2) hash computations: the birthday bound.

3.  MD5:      2^64   (practical; real MD5 collisions take seconds today)
    SHA-256:  2^128  (infeasible)
```

So a hash gives only **half its length** in collision security. SHA-1 (160-bit, bound 2⁸⁰) fell to the 2017 **SHAttered** collision, with shortcuts well below even that bound.

---

## Q4: Hash vs MAC vs signature

For each goal, choose **plain hash**, **HMAC**, or **digital signature**, and explain.

1. Detect accidental corruption of a downloaded ISO when the checksum comes from a trusted page
2. Two servers that share a secret key confirm API messages weren't altered in transit
3. A software vendor lets millions of users verify that an update really came from them
4. A court must be convinced that a specific person approved a contract

**Solution**

| # | Choice | Why |
|---|--------|-----|
| 1 | Plain hash | No adversary forging the checksum itself; only integrity against accidents |
| 2 | **HMAC** | Shared secret gives integrity **and** authenticity between two parties; fast |
| 3 | **Digital signature** | Users have only the vendor's **public** key; no shared secret needed |
| 4 | **Digital signature** | Only the signer holds the private key, so it gives **non-repudiation**. An HMAC can't, because both parties hold the same key and either could have produced it |

---

## Q5: Why HMAC instead of H(key ‖ message)?

**Solution**

With Merkle–Damgård hashes (MD5, SHA-1, SHA-256), `H(key ‖ message)` is vulnerable to a **length-extension attack**: knowing the tag for `message`, an attacker can compute a valid tag for `message ‖ padding ‖ extra` **without the key**. HMAC's nested construction, `H((K ⊕ opad) ‖ H((K ⊕ ipad) ‖ m))`, blocks this. Use a vetted HMAC library rather than inventing your own construction.

---

## Q6: Validating a certificate chain

A browser receives this chain for `shop.example.com`:

```text
[leaf]          CN = shop.example.com    issued by: Example Issuing CA 2
[intermediate]  CN = Example Issuing CA 2 issued by: Example Root CA
[root]          CN = Example Root CA      (in the browser's trust store)
```

List what the browser checks. Then say what happens if (a) the leaf expired yesterday, (b) the user typed `www.shop.example.com`, or (c) the intermediate was revoked.

**Solution**

For each link: the **signature** verifies with the issuer's public key; the **validity dates** cover today; the issuer is allowed to act as a CA (basicConstraints); the certificate isn't **revoked**. The chain must end at a **trusted root**, and the leaf's **Subject Alternative Name** must match the hostname.

- (a) **Expired:** validation fails; the browser shows a full-page warning.
- (b) **Name mismatch:** fails unless the SAN list includes `www.shop.example.com` or a wildcard `*.shop.example.com`.
- (c) **Revoked intermediate:** every certificate it issued becomes untrusted, if the client checks revocation (CRL, OCSP, or stapled OCSP).

---

## Q7: Case lessons

1. **DigiNotar (2011):** what went wrong, and what did it prove about the CA model?
2. **Heartbleed (2014):** which CIA property was violated, and why did fixing it require new certificates?

**Solution**

1. Attackers compromised a trusted Dutch CA and issued **fraudulent certificates** (including `*.google.com`) used to intercept Iranian users' traffic. Because **any** trusted CA can vouch for **any** domain, the system is only as strong as its weakest CA. Responses: browsers removed DigiNotar (it went bankrupt), and the ecosystem adopted **Certificate Transparency** logs so mis-issued certificates become publicly visible.
2. A missing bounds check in OpenSSL's heartbeat extension leaked up to 64 KB of server memory per request: a **confidentiality** failure. That memory could contain **private keys**, so after patching, sites had to **revoke and reissue certificates** and users had to change passwords. Patching alone didn't undo the possible key exposure.

---

## Q8: Order the TLS 1.3 handshake

Put these in order: *server sends certificate and CertificateVerify*, *client sends ClientHello with key share*, *both derive session keys*, *client verifies the chain and hostname*, *encrypted application data flows*, *server replies with ServerHello and its key share*.

**Solution**

```text
1. ClientHello (supported ciphers + ECDHE key share)
2. ServerHello (chosen cipher + its key share)
3. both sides derive the handshake/session keys from the ECDHE exchange
4. server sends Certificate + CertificateVerify (signature proving key ownership) + Finished
5. client verifies the chain, hostname and signature, then sends Finished
6. encrypted application data (AES-GCM or ChaCha20-Poly1305)
```

Asymmetric crypto **authenticates and agrees on keys**; symmetric crypto protects the data. Ephemeral ECDHE gives **forward secrecy**: stealing the server's private key later doesn't decrypt past sessions.

---

⬅️ Previous: [01 · Exercises: Cryptography](01-cryptography-exe.md)
➡️ Next: [03 · Exercises: Authentication](03-authentication-exe.md)
