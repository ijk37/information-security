# 04-03: Network & Credential Attacks

Once data leaves an endpoint it crosses networks the owner doesn't control, and once a login form is on the internet, anyone can knock. This lesson covers the two classic network attacks, **man-in-the-middle** and **denial of service**, and the family of **password and credential attacks**.

---

## Man-in-the-Middle (MITM)

An attacker secretly **intercepts, and possibly alters,** communication between two parties who believe they're talking directly to each other.

```text
Normal:   Alice ◄──────────────────────────► Bank
MITM:     Alice ◄────► Attacker ◄────────► Bank
                 (reads, records, or modifies everything)
```

| Technique | How it works | Where |
|-----------|--------------|-------|
| **ARP spoofing** | Fake ARP replies link the attacker's MAC address to the gateway's IP, so local traffic flows through the attacker | Local network (link layer) |
| **DNS spoofing / cache poisoning** | Forged DNS answers send the victim to the attacker's server while the URL looks normal | Resolver or local network |
| **Rogue / evil-twin access point** | A fake Wi-Fi network named like a trusted one ("Airport_Free_WiFi") | Public Wi-Fi |
| **SSL/TLS stripping** | Downgrades a connection from HTTPS to HTTP before the user notices | Any on-path position |

**Primary defenses:** end-to-end encryption (**TLS/HTTPS**) with proper **certificate validation**; **HSTS** to prevent HTTPS downgrades; **VPNs** on untrusted networks; DNSSEC; and switch features such as Dynamic ARP Inspection. (The network-layer details are in [05-04](05-04-traffic-encryption-and-wifi.md).)

> The HTTPS padlock is **necessary but not sufficient**. If a user clicks through a certificate warning, the attacker's own certificate is accepted and the MITM succeeds.

---

## Denial of Service (DoS / DDoS)

A denial-of-service attack overwhelms a system's resources so legitimate users can't reach it. It's a direct attack on **availability**.

| | DoS | DDoS |
|---|---|---|
| Source | A **single** machine | **Many** compromised machines (a **botnet**) |
| Volume | Limited by one connection | Can exceed terabits per second |
| Blocking | Block one IP address | Traffic comes from thousands of IPs, so simple blocking fails |

**Botnets** are often built from IoT devices with default passwords. In 2016 the **Mirai** botnet used hundreds of thousands of cameras and routers to knock the DNS provider Dyn offline, taking Twitter, Netflix, and others down with it.

### Layers attackers target

| Category | Target | Examples |
|----------|--------|----------|
| **Volumetric** | Network **bandwidth** | UDP flood, ICMP flood, **DNS amplification** |
| **Protocol** | Connection state in servers, firewalls, load balancers | **SYN flood**, Smurf attack, Ping of Death |
| **Application-layer (Layer 7)** | The web application itself | HTTP GET/POST floods, **Slowloris** (holding connections open slowly) |

**Mitigations:** traffic scrubbing services and CDNs that absorb floods before they reach the origin; rate limiting; auto-scaling; upstream ISP filtering; SYN cookies; dedicated DDoS protection (Cloudflare, AWS Shield, Akamai).

> **Amplification** abuses services that send a reply much larger than the request (DNS, NTP, memcached). The attacker spoofs the victim's IP as the source, so the victim receives the amplified flood.

---

## Password & Credential Attacks

| Attack | How it works | What it's up against |
|--------|--------------|----------------------|
| **Brute force** | Systematically tries **every combination** against one account | Lockouts and rate limits (online); slow hashes (offline) |
| **Dictionary attack** | Tries common words and **known leaked passwords** | Not using common passwords |
| **Credential stuffing** | Reuses **breached username/password pairs** across other sites | Unique passwords per site; MFA |
| **Password spraying** | Tries **one common password against many accounts** to stay under lockout thresholds | MFA; banned-password lists; monitoring for many-account failures |
| **Offline cracking** | Guesses against a **stolen hash file** at full hardware speed | Salted, slow password hashing |

```text
Brute force:        1 account  × millions of passwords
Password spraying:  millions of accounts × 1–3 common passwords   ("Winter2026!")
Credential stuffing: millions of (user, password) pairs, each tried once per site
```

### The key defense: MFA

MFA stops the overwhelming majority of these attacks even when a password is fully compromised. Pair it with:

- **unique passwords per site** (a password manager makes this practical);
- **account lockout or progressive delays** and rate limiting;
- checking new passwords against **breached-password lists**;
- alerting on many failed logins across many accounts (spraying) or impossible-travel logins.

You'll build a detector for these patterns in [Project 07 · Auth-Log Triage](../04-projects/07-auth-log-triage/README.md).

---

## Mapping Attacks to CIA

| Attack | Primary CIA impact |
|--------|-------------------|
| MITM eavesdropping | Confidentiality |
| MITM modification | Integrity |
| DoS / DDoS | Availability |
| Credential stuffing → account takeover | Confidentiality (and integrity, if data is changed) |

---

## Quick Reference

| Term | Definition |
|------|------------|
| MITM | Secret interception between two parties |
| ARP spoofing | Fake ARP replies redirect LAN traffic |
| SSL stripping | Downgrade HTTPS → HTTP; stopped by HSTS |
| DoS vs DDoS | One source vs a botnet of many |
| SYN flood | Exhausts half-open connection tables |
| Spraying | One password, many accounts |
| Stuffing | Leaked pairs reused on other sites |

## Common Mistakes

- Mixing up DoS (one source) and DDoS (many sources). It's a classic exam question.
- Thinking DDoS steals data. It attacks availability.
- Confusing password spraying with brute force; spraying deliberately avoids lockouts.
- Assuming HTTPS alone defeats MITM even when users ignore certificate warnings.

---

> **Exercises:** [04 · Threats & Attacks exercises](../02-exercises/04-threats-and-attacks-exe.md)

---

⬅️ Previous: [04-02: Malware Families & Social Engineering](04-02-malware-and-social-engineering.md)
➡️ Next: [04-04: Web Attacks, Zero-Days, APTs & Insiders](04-04-web-advanced-insider-threats.md)
