# 05-04: TLS, HSTS, DNSSEC & Wi-Fi Security

A VPN protects a whole connection to a network. Most traffic is protected more narrowly, one connection to one service, by **TLS**. This lesson covers how TLS and its companions (HSTS, certificate pinning, DNSSEC) close specific gaps, how man-in-the-middle attacks work at the network layer, and how Wi-Fi security evolved from WPA2 to WPA3.

---

## TLS: Encrypting the Web

**TLS** (Transport Layer Security) protects data moving between you and **one specific service**; most visibly, it's the HTTPS in your browser. The handshake is covered step by step in [02-04](02-04-pki-failures-and-tls.md).

### TLS vs. VPN: different scopes

| | TLS | VPN |
|---|---|---|
| Protects | **One connection to one service** | **All traffic** between a device and a network |
| Set up by | The application (browser, app) | The operating system / VPN client |
| Hides from the local network | Content (but not which sites, via DNS/SNI) | Content **and** destinations (from the local network) |
| Example where it's enough | Online banking from home: the bank's TLS protects the session end to end | Reaching an internal HR system that isn't exposed to the internet at all |

> [!WARNING]
> TLS protects data **in transit**. It says nothing about the site's **internal** security. A site can have flawless TLS and still suffer a Capital One-style breach entirely behind that encrypted connection. "Traffic is encrypted" and "the network behind it is secure" are two separate claims; verify both.

---

## HSTS & Certificate Pinning

| Mechanism | Problem it solves | How |
|-----------|-------------------|-----|
| **HSTS** (HTTP Strict Transport Security) | **SSL stripping**: the first request to `http://bank.com` can be intercepted and kept on HTTP | The server sends `Strict-Transport-Security: max-age=31536000; includeSubDomains`; the browser then **always** uses HTTPS for that site. The **HSTS preload list** built into browsers protects even the very first visit |
| **Certificate pinning** | A rogue but **validly signed** certificate (e.g., from a compromised CA like DigiNotar) | The app hard-codes which certificate or public key it trusts for a site and rejects anything else |

Pinning is powerful but brittle: if you rotate keys without updating the pin, your own app locks users out. Browsers abandoned public HTTP key pinning (HPKP) for that reason; pinning survives mainly in mobile apps, and **Certificate Transparency** now covers much of the same risk.

---

## DNS Security: Spoofing & DNSSEC

DNS translates names to IP addresses, and **by default its responses aren't authenticated at all**.

| Attack | How |
|--------|-----|
| **DNS spoofing / cache poisoning** | Forge a response so a resolver caches a malicious IP; victims are sent to the attacker's server while the URL looks completely normal |
| **DNS hijacking** | Change the records at the registrar or on a compromised router |

**DNSSEC** (DNS Security Extensions) adds **digital signatures** to DNS records, with a chain of trust from the root zone down, so a validating resolver can verify a response truly came from the domain owner. It provides **integrity and authenticity**, not confidentiality. **DNS over HTTPS / DNS over TLS (DoH/DoT)** encrypt queries for privacy; that is a different problem.

DNS sits underneath almost everything else in this module. A forged DNS answer can undermine trust in a perfectly secure destination (although TLS certificate validation will still catch the impostor, if users don't click through warnings).

### Why HSTS + DNSSEC still isn't enough

Both protect the **path to a service**. Neither stops an attacker who is already **inside** a flat, unsegmented network from moving laterally to the database. Transport protections and **internal segmentation** solve different problems.

---

## Man-in-the-Middle at the Network Layer

[04-03](04-03-network-and-credential-attacks.md) introduced MITM conceptually. Here's where it happens in practice:

| Attack | Layer | Mechanism | Counter |
|--------|-------|-----------|---------|
| **ARP spoofing** | Link | Forged ARP replies make devices send traffic through the attacker instead of the real gateway | Dynamic ARP Inspection, static ARP for critical hosts, TLS |
| **Rogue access point / evil twin** | Link / Wi-Fi | A fake network mimicking a trusted SSID captures everyone who joins | WPA3-Enterprise with certificate validation, VPN, user caution |
| **DNS spoofing** | Application | Forged name resolution | DNSSEC, TLS certificate validation |
| **TLS stripping** | Application | Downgrade HTTPS → HTTP | HSTS + preload |

TLS and a properly configured VPN both defeat these attacks **even if the attacker sits directly on the path**: the traffic itself stays unreadable and tamper-evident.

---

## Wi-Fi Security: WEP → WPA2 → WPA3

| Standard | Year | Encryption | Status / weakness |
|----------|------|------------|-------------------|
| **WEP** | 1997 | RC4 | Broken; crackable in minutes |
| **WPA** | 2003 | TKIP (RC4-based stopgap) | Deprecated |
| **WPA2** | 2004 | **AES-CCMP** | Still common. Two separate weaknesses: (1) in **WPA2-Personal**, a captured **4-way handshake** allows **offline dictionary attacks** on the passphrase; (2) the **KRACK** (Key Reinstallation Attack, 2017) flaw let attackers force nonce reuse (patched in clients) |
| **WPA3** | 2018 | AES-CCMP (GCMP-256 in the Enterprise 192-bit mode) | **SAE** (Simultaneous Authentication of Equals, "Dragonfly") replaces the pre-shared-key handshake and **resists offline guessing**; provides **forward secrecy** |

**Forward secrecy** means capturing today's traffic doesn't help decrypt it later, even if the password leaks. **WPA2/WPA3-Enterprise** (802.1X with a RADIUS server) gives each user their own credentials instead of one shared passphrase, which is the right choice for organizations.

---

## Quick Reference

| Tool | Solves |
|------|--------|
| TLS | Confidentiality + integrity of one connection |
| VPN | Protects all traffic between device and network |
| HSTS | SSL stripping / HTTP downgrade |
| Certificate pinning | Rogue but validly signed certificates |
| DNSSEC | Forged DNS answers (integrity, not privacy) |
| DoH / DoT | DNS privacy |
| WPA3 SAE | Offline passphrase guessing; adds forward secrecy |

## Common Mistakes

- Thinking DNSSEC encrypts DNS. It **signs** it.
- Treating TLS and VPN as interchangeable.
- Calling KRACK an offline password-guessing attack. Offline guessing of a captured handshake and KRACK's key reinstallation are different WPA2 weaknesses.
- Assuming HTTPS on the front end means the back end is secure.

---

> **Exercises:** [05 · Network Security exercises](../02-exercises/05-network-security-exe.md)

---

⬅️ Previous: [05-03: Cloud Security Groups & VPNs](05-03-cloud-security-and-vpns.md)
➡️ Next: [05-05: Segmentation, Zero Trust & Network Monitoring](05-05-segmentation-and-monitoring.md)
