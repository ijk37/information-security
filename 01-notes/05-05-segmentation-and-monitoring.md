# 05-05: Segmentation, Zero Trust & Network Monitoring

Firewalls, VPNs, and TLS decide what may connect and protect what's in transit. This lesson covers the layers for when those fail: **limiting the blast radius** (segmentation, Zero Trust, network access control) and **watching the network** (IDS/IPS, SIEM, honeypots), plus DDoS mitigation. Two case studies show what happens when these layers are missing.

---

## Network Segmentation & VLANs

**Segmentation** splits a network into isolated zones, so a compromise in one zone doesn't automatically grant access to every other zone.

- **VLANs** (Virtual LANs) implement it logically, separating devices on the **same physical switches** into different broadcast domains.
- **Subnets + firewall rules between them** enforce which zones may talk to which (see the subnetting example in [05-01](05-01-networking-for-security.md)).
- A well-segmented network puts **guest, vendor, and IoT** access in their own zones, far from payment systems and sensitive data.
- A **DMZ** (screened subnet) holds internet-facing servers between two firewalls.

Segmentation only works if it's **enforced end to end**: one overlooked connection between zones defeats the whole design.

---

## Case Spotlight: Target's HVAC Vendor Breach (2013)

| Step | What happened |
|------|---------------|
| 1 | Attackers phished **Fazio Mechanical**, an HVAC vendor with remote access to Target for billing and project management, and stole its network credentials |
| 2 | Those credentials opened Target's **vendor portal**, which was **not segmented** from the rest of Target's network |
| 3 | Attackers **moved laterally** to the **point-of-sale** systems and installed card-scraping malware on payment terminals |
| 4 | **40 million** card numbers and **70 million** customer records exposed |
| 5 | Target's malware-detection system **flagged the intrusion**, but the alerts **weren't acted on in time** |

Two missing layers: **segmentation** (vendor access should never reach POS) and **response to detection**.

---

## Zero Trust Architecture

Traditional security trusted anything already **inside the perimeter**. Zero Trust flips this:

> **Never trust, always verify.** No device or account is trusted by default, inside or outside the network; every request is verified on its own merits.

| Perimeter model | Zero Trust (NIST SP 800-207) |
|-----------------|------------------------------|
| Hard shell, soft interior | No implicit trust anywhere |
| One gate: the VPN or firewall | **Continuous** authentication and authorization per request |
| Network location = trust | Identity, device health, and context = trust |
| Broad network access once connected | **Least-privilege** access to specific applications |

**Case: Colonial Pipeline (May 2021).** Attackers logged into a **legacy VPN account** that was no longer in use, had **no MFA**, and whose password had appeared in a leak. The DarkSide ransomware that followed led the company to shut down the largest fuel pipeline on the US East Coast for days, and it paid about **$4.4 million** in ransom (part was later recovered by the FBI). One trusted-once-inside account was enough.

Zero Trust doesn't replace firewalls, VPNs, or segmentation. It **changes the assumption** all of them operate under. **Segmentation and Zero Trust are complementary**: segmentation limits where traffic can go; Zero Trust verifies every request even within a segment.

---

## Network Access Control (NAC) & 802.1X

**NAC** checks a device's identity and security posture (patched? encrypted? managed?) **before** it joins the network at all, not just at the application login.

**IEEE 802.1X** is the standard behind it: a device must authenticate to the switch port or wireless access point (usually against a RADIUS server) before it's granted network access, and can then be placed in a specific VLAN.

This would have addressed Target's failure mode directly: a vendor device could be limited to only the segment it actually needed. NAC pushes the "who's allowed here?" decision down to **the network jack or access point itself**.

---

## Watching the Network

### IDS vs. IPS

| | IDS (Intrusion Detection System) | IPS (Intrusion Prevention System) |
|---|---|---|
| Placement | Out of band, watching a copy of traffic | **Inline**, traffic passes through it |
| Action | **Alerts** | **Blocks** in real time (and alerts) |
| Risk | Missed attacks if nobody reads alerts | **False positives block legitimate traffic** |

| Detection method | How | Strength | Weakness |
|------------------|-----|----------|----------|
| **Signature-based** | Matches known attack patterns | Precise, few false positives | Blind to new attacks |
| **Anomaly-based** | Flags deviation from a learned **baseline** | Can catch novel attacks | More false positives |

Neither replaces a firewall: a firewall decides **what may connect**; IDS/IPS watches **what allowed traffic actually does**.

| Tool | Focus |
|------|-------|
| **Snort** | One of the oldest open-source, signature-based IDS/IPS; still maintained |
| **Suricata** | Newer, multi-threaded, often faster on high-traffic links; reads many Snort rules |
| **Zeek** (formerly Bro) | Rich traffic **logging and analysis** rather than simple signatures; popular for investigations |

### SIEM & the SOC

A **SIEM** (Security Information and Event Management) system aggregates logs and alerts from firewalls, IDS/IPS, servers, endpoints, and cloud services into one place. Its job is **correlation**: one failed login means little; the same account failing logins from five countries in an hour means a great deal.

A **Security Operations Center (SOC)** is the team, often working in shifts, that watches SIEM output, triages alerts, and investigates. Every log source is more useful together than alone, and a SIEM makes that true in practice. Target shows the flip side: **detection without response is worthless.**

### Honeypots & deception

A **honeypot** is a deliberately fake, monitored system with **no legitimate reason for anyone to touch it**, so any interaction is inherently suspicious. This flips the detection problem: instead of finding the attacker in a sea of legitimate traffic, you wait for them to step somewhere only they would step. **Deception technology** extends the idea across a network with fake credentials ("honeytokens"), fake file shares, and fake admin panels, all wired to alerts.

| | IDS | IPS | Honeypot |
|---|---|---|---|
| Unique ability | Passive visibility with zero risk of blocking good traffic | Stops attacks inline, automatically | Near-zero false positives; reveals attacker tools and intent |

---

## DDoS Mitigation

A **Distributed Denial-of-Service** attack floods a target from many sources (a botnet) to exhaust its capacity: a direct attack on **availability**. Like a traffic jam that floods a highway with more cars than it can carry, it floods a service with more requests than it can handle.

```text
Attacker ─► Botnet (thousands of compromised devices) ─► massive traffic ─► Victim ─► slow / unavailable
```

| Type | Target | Examples |
|------|--------|----------|
| Volumetric | Bandwidth | UDP/ICMP floods, DNS amplification |
| Protocol | Connection state | SYN flood, Smurf, Ping of Death |
| Application | Web servers/apps | HTTP GET/POST floods, Slowloris |

Mitigation relies on **scrubbing services and CDNs** that absorb and filter traffic before it reaches the origin, plus **rate limiting**, auto-scaling, and **segmentation** so a flood against one service doesn't take down everything else.

---

## Defense in Depth for Networks, End to End

| Layer | Controls | Case where it was missing |
|-------|----------|---------------------------|
| The gate | Firewalls, WAFs, security groups | Capital One (misconfigured WAF) |
| Blast-radius limits | Segmentation, VLANs, Zero Trust, NAC, MFA on remote access | Target (flat vendor access), Colonial Pipeline (old VPN account) |
| Protecting traffic | TLS, VPNs, DNSSEC, WPA3 | — |
| Catching what gets through | IDS/IPS, SIEM, SOC, honeypots | Target (alerts ignored) |

**Building networks the right way:** default-deny everywhere and audit rules regularly; **MFA on every remote-access account**, including old ones; segment vendor and IoT access; and treat "traffic is encrypted" and "the network is secure" as separate claims.

---

## Quick Reference

| Term | Definition |
|------|------------|
| Segmentation / VLAN | Isolated zones to contain breaches |
| Zero Trust | Verify every request; no implicit trust by location |
| NAC / 802.1X | Authenticate devices before network access |
| IDS / IPS | Detect / detect and block |
| Signature vs anomaly | Known patterns vs deviation from baseline |
| SIEM / SOC | Log correlation platform / team that responds |
| Honeypot | Decoy system; any touch is suspicious |

## Common Mistakes

- Calling Zero Trust a product. It's an architecture and a set of principles.
- Treating segmentation and Zero Trust as alternatives; they're complementary.
- Buying detection tools without staffing a response process.
- Confusing IDS (alerts) with IPS (blocks).

---

> **Exercises:** [05 · Network Security exercises](../02-exercises/05-network-security-exe.md) · **Project:** [07 · Auth-Log Triage](../04-projects/07-auth-log-triage/README.md)

---

⬅️ Previous: [05-04: TLS, HSTS, DNSSEC & Wi-Fi Security](05-04-traffic-encryption-and-wifi.md)
➡️ Next: [06-01: Malware Types & Behavior](06-01-malware-types-and-behavior.md)
