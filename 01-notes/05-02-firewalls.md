# 05-02: Firewalls: Types, Rules & Misconfigurations

A **firewall** sits at a boundary, between the internet and your network or between two internal segments, and decides what traffic may cross. It's the first gate in a network's defense in depth, and in practice it fails far more often through **bad rules** than through bad technology.

---

## What a Firewall Does

Every decision is based on **rules** that typically match on:

```text
source address · destination address · destination port · protocol  →  action (allow / deny)
```

### Two default philosophies

| Philosophy | Behavior | Risk of a mistake |
|------------|----------|-------------------|
| **Default-deny** (allow-list) | Block everything; allow listed exceptions | A **missing allow** rule breaks a service, which is visible and gets fixed |
| **Default-allow** (block-list) | Allow everything; block listed exceptions | A **missing block** rule silently exposes a service, which is invisible until exploited |

**Default-deny is almost always the safer starting point.** An accidentally missing block rule is far more dangerous than an accidentally missing allow rule. Most rule sets end with an explicit or implicit `deny ANY ANY`.

---

## Firewall Types

| Type | What it inspects | Strength | Limitation |
|------|------------------|----------|------------|
| **Packet-filtering** (stateless) | Each packet's header **in isolation** | Fast, simple (router ACLs) | No memory: can't tell a real reply from a forged one |
| **Stateful** | Tracks **connections** in a state table | Recognizes legitimate return traffic automatically | More resource-intensive, which SYN floods exploit |
| **Next-generation (NGFW)** | Adds **application and content awareness**, user identity, IPS, TLS inspection | Can block "Facebook games" while allowing Facebook | Cost, complexity, privacy concerns with TLS inspection |
| **Web Application Firewall (WAF)** | **HTTP requests** to one specific web app | Filters SQLi, XSS, and bot traffic before it reaches the app | Only protects web apps; must be tuned; misconfiguration can be severe |
| **Host-based firewall** | Traffic to and from one machine (Windows Defender Firewall, `iptables`/`nftables`) | Protects even inside a "trusted" network | Must be managed on every host |

### Stateful inspection in action

A stateful firewall watches the [three-way handshake](05-01-networking-for-security.md#the-tcp-three-way-handshake) and records each connection. Once established, **return traffic is allowed automatically** without an explicit rule for every reply, while an unsolicited packet pretending to be a reply has no matching state entry and is dropped.

---

## Writing Rules: a Concrete Example

A small company runs a public **web server** and a **database server** that only the web server should reach.

| # | Source | Destination | Port | Protocol | Action | Why |
|---|--------|-------------|------|----------|--------|-----|
| 1 | ANY | web-server | 443 | TCP (HTTPS) | **allow** | The public must reach the website |
| 2 | web-server | db-server | 5432 | TCP | **allow** | Only the app talks to the database |
| 3 | admin-subnet | web-server, db-server | 22 | TCP (SSH) | **allow** | Administration from a known network only |
| 4 | ANY | ANY | ANY | ANY | **deny** | Default-deny catches everything else |

> [!IMPORTANT]
> **Rules are evaluated in order, and most engines stop at the first match.** Rule ordering mistakes are a common, quiet source of real breaches.

### Diagnosing an ordering mistake

```text
1. allow  source=ANY  destination=ANY            port=ANY  protocol=ANY
2. deny   source=ANY  destination=database-server port=ANY protocol=ANY
```

Rule 1 matches **every** packet first, so rule 2 is **never evaluated**. It is a *shadowed* rule, and the database is fully exposed. The fix is to put specific denies before broad allows, or better, to replace the "allow everything" rule with specific allows above a final deny.

---

## Common Firewall Misconfigurations

| Misconfiguration | Why it happens | Consequence |
|------------------|----------------|-------------|
| **Overly broad rules** (`allow ANY ANY ANY`) | Added during testing, never removed | Firewall effectively disabled |
| **Forgotten temporary rules** | Opened for a one-off vendor task | Permanent hole nobody remembers |
| **Rule-order mistakes** | A broad allow placed above a specific deny | Deny rule silently shadowed |
| **Trusting internal traffic by default** | "Inside is safe" thinking | Free lateral movement after one breach; the assumption **Zero Trust** removes |
| **Exposed management interfaces** | Admin panels reachable from the internet | Direct path to full control |
| **No egress filtering** | Only inbound traffic is considered | Malware calls home and data leaves freely |

**Hygiene:** document a business owner and justification for every rule, give temporary rules an expiry date, review rule sets regularly, and use tools that flag shadowed and unused rules (you'll build one in [Project 06](../04-projects/06-firewall-rule-analyzer/README.md)).

---

## Proxy Servers vs. Firewalls

| | Forward proxy | Reverse proxy |
|---|---|---|
| Sits in front of | **Clients** | **Servers** |
| Relays | Outbound requests to the internet | Inbound requests to the right backend |
| Typical uses | Content filtering, anonymizing, caching for staff | Load balancing, TLS termination, caching, WAF |

A **firewall** decides whether traffic is allowed at all. A **proxy** actually **participates in the conversation**: it terminates the connection and opens a new one, which lets it inspect and modify traffic more deeply. Many WAFs are implemented as reverse proxies, which is part of why misconfiguring one can be so consequential (see the Capital One case in [05-03](05-03-cloud-security-and-vpns.md)).

---

## Quick Reference

| Concept | Key point |
|---------|-----------|
| Default-deny | Block all, allow exceptions; the safer default |
| Packet filter | Stateless, header only |
| Stateful | Tracks connections; allows return traffic |
| NGFW | Application/user aware |
| WAF | Protects one web app at HTTP level |
| First match wins | Order specific rules above broad ones |
| Shadowed rule | A rule that can never match because an earlier rule catches its traffic |

## Common Mistakes

- Putting a broad allow above a specific deny.
- Treating a WAF as a network firewall, or a network firewall as protection against SQLi.
- Filtering inbound only and ignoring outbound (egress) traffic.
- Leaving "temporary" rules with no owner or expiry.

---

> **Exercises:** [05 · Network Security exercises](../02-exercises/05-network-security-exe.md) · **Project:** [06 · Firewall Rule Analyzer](../04-projects/06-firewall-rule-analyzer/README.md)

---

⬅️ Previous: [05-01: Networking Basics for Security](05-01-networking-for-security.md)
➡️ Next: [05-03: Cloud Security Groups & VPNs](05-03-cloud-security-and-vpns.md)
