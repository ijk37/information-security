# 05-01: Networking Basics for Security

So far we've protected data at rest (encryption), data's integrity (hashes and signatures), and who may log in (authentication). None of that helps if an attacker can sit on the network between two honest endpoints and manipulate what flows through. **Network security** asks three questions: *who can reach this system at all, what path does traffic take, and can anyone watching that path learn or change anything?* To answer them you need the vocabulary firewall rules are written in.

---

## Vocabulary

| Term | Meaning |
|------|---------|
| **Packet** | A small chunk of data with a **header** (source, destination, protocol) that networks actually move |
| **Port** | A numbered endpoint (0–65535) that identifies **which service** traffic is for, e.g. 443 for HTTPS |
| **Firewall** | A control point that allows or blocks traffic based on rules |
| **VPN** | An encrypted tunnel carrying traffic across an untrusted network |

---

## The TCP/IP Model

| Layer | Protocols | Security relevance |
|-------|-----------|--------------------|
| **Application** | HTTP, DNS, SMTP, SSH | TLS, WAFs, and application-layer firewalls operate here; SQLi and XSS live here |
| **Transport** | **TCP** (reliable, connection-oriented), **UDP** (fast, connectionless) | Traffic identified by **port number**; SYN floods target TCP |
| **Internet / Network** | **IP**, ICMP | Addressing and routing; IP spoofing, ICMP floods, IPsec |
| **Link** | Ethernet, Wi-Fi, **ARP** | Local delivery by MAC address; **ARP spoofing** and rogue access points happen here |

**ARP spoofing**, in detail: ARP maps IP addresses to MAC addresses on a local network, and it has **no authentication**. An attacker sends forged ARP replies claiming "the gateway's IP is at *my* MAC address," and the victims' traffic flows through the attacker's machine: a man-in-the-middle at the link layer.

The 7-layer **OSI model** splits these further (Physical, Data Link, Network, Transport, Session, Presentation, Application); security tools are often described by OSI layer ("a Layer 7 firewall").

---

## Ports You Should Know

| Port | Protocol | Notes |
|------|----------|-------|
| 20/21 | FTP | Unencrypted file transfer; avoid |
| **22** | **SSH** | Encrypted remote administration; constantly brute-forced |
| 23 | Telnet | **Unencrypted** remote login; never expose |
| **25** | **SMTP** | Mail transfer between servers |
| **53** | **DNS** | Name resolution (UDP and TCP); abused for amplification and tunneling |
| **80** | **HTTP** | Unencrypted web |
| **443** | **HTTPS** | Web over TLS |
| 445 | SMB | Windows file sharing; WannaCry's propagation port |
| **3389** | **RDP** | Windows Remote Desktop; a **top ransomware entry point** when exposed |
| 5432 / 3306 | PostgreSQL / MySQL | Databases should **never** face the internet |

A firewall rule almost always references a port, so this is the vocabulary the next lesson uses.

---

## IP Addresses, Subnets & CIDR

An **IPv4 address** (e.g. `192.168.1.10`) is 32 bits written as four octets. A **subnet** groups addresses that can reach each other directly. **CIDR notation** (`/24`) states how many leading bits are the fixed **network** portion; the rest identify **hosts**.

```text
192.168.1.10 /24
└──── network (24 bits) ────┘└ host (8 bits) ┘

Total addresses = 2^(32 − prefix)        Usable hosts = 2^(32 − prefix) − 2
/24 → 2^8 = 256 addresses → 254 usable
/26 → 2^6 =  64 addresses →  62 usable
```

Two addresses in every subnet are reserved: the **network address** (all host bits 0) and the **broadcast address** (all host bits 1).

| Prefix | Mask | Addresses | Usable |
|--------|------|-----------|--------|
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |

**Private ranges** (RFC 1918), not routed on the internet: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`.

---

## Worked Example: Subnetting for Segmentation

Divide `192.168.1.0/24` into four `/26` subnets.

```text
Borrow 2 host bits: /24 → /26  →  2^2 = 4 subnets
Each /26 has 32 − 26 = 6 host bits → 2^6 = 64 addresses → 62 usable
Block size = 256 − 192 = 64, so subnets start at .0, .64, .128, .192
```

| Subnet | Address range | Usable hosts | Broadcast | Assigned to |
|--------|---------------|--------------|-----------|-------------|
| 192.168.1.0/26 | .0 – .63 | .1 – .62 | .63 | **Servers** |
| 192.168.1.64/26 | .64 – .127 | .65 – .126 | .127 | **Employee devices** |
| 192.168.1.128/26 | .128 – .191 | .129 – .190 | .191 | **Guest Wi-Fi** |
| 192.168.1.192/26 | .192 – .255 | .193 – .254 | .255 | **Vendor access** |

Smaller subnets aren't just tidy. With a firewall between them, they are a direct tool for **limiting how far an attacker can reach after one breach**: a compromised guest laptop lands in `.128/26` and has no route to the servers in `.0/26` unless a rule allows it. That's **network segmentation**, covered in [05-05](05-05-segmentation-and-monitoring.md).

---

## The TCP Three-Way Handshake

TCP connections open with three messages:

```text
Client                                   Server
  │ ── SYN,     seq = 100 ──────────────► │   "I want to connect; my sequence starts at 100"
  │ ◄── SYN-ACK, seq = 800, ack = 101 ── │   "OK; mine starts at 800; I expect your 101 next"
  │ ── ACK,     ack = 801 ──────────────► │   "Got it; I expect your 801 next"
  │ ═════════ data transfer ═══════════ │
  │ ── FIN ──► ◄── ACK ── ◄── FIN ── ACK ──► │   four-way teardown
```

A **stateful firewall** tracks this exchange per connection. It's also why a **SYN flood** works: the attacker sends a flood of SYNs and never completes the handshake, filling the server's (or firewall's) table of **half-open connections** until legitimate clients can't connect. **SYN cookies** defend against it by not storing state until the final ACK arrives.

### Flow control vs. congestion control

| Mechanism | Protects | How |
|-----------|----------|-----|
| **Flow control** | The **receiver** | A sliding *receive window* caps unacknowledged data in flight |
| **Congestion control** | The **network** | *Slow start*, then **AIMD** (additive increase, multiplicative decrease) on packet loss |

Legitimate TCP backs off when it sees loss. Floods don't, and that abnormal pattern is part of what makes them **detectable** by an IDS/IPS.

---

## Quick Reference

| Item | Fact |
|------|------|
| TCP vs UDP | Reliable + handshake vs connectionless |
| Must-know ports | 22 SSH, 25 SMTP, 53 DNS, 80 HTTP, 443 HTTPS, 3389 RDP |
| Usable hosts | `2^(32−prefix) − 2` |
| Reserved per subnet | Network and broadcast addresses |
| Handshake | SYN → SYN-ACK → ACK |
| SYN flood | Exhausts half-open connection tables; mitigated by SYN cookies |

## Common Mistakes

- Forgetting to subtract 2 for network and broadcast addresses.
- Mixing up the order: it's SYN, **SYN-ACK**, ACK.
- Assuming private IP addresses are "secure." Without filtering, an attacker on the inside reaches them all.
- Exposing RDP (3389) or databases directly to the internet.

---

> **Exercises:** [05 · Network Security exercises](../02-exercises/05-network-security-exe.md) · **Project:** [06 · Firewall Rule Analyzer](../04-projects/06-firewall-rule-analyzer/README.md)

---

⬅️ Previous: [04-04: Web Attacks, Zero-Days, APTs & Insiders](04-04-web-advanced-insider-threats.md)
➡️ Next: [05-02: Firewalls: Types, Rules & Misconfigurations](05-02-firewalls.md)
