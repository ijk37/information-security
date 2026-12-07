# 05-03: Cloud Security Groups & VPNs

Cloud platforms replaced physical firewalls with software rules attached to every resource, and remote work made the VPN the front door of the corporate network. Both are powerful, and both have produced some of the most expensive breaches on record.

---

## Cloud Network Security: Security Groups

In AWS, Azure, and Google Cloud, **security groups** (and network ACLs) are software-defined firewalls attached **directly to individual resources** such as virtual machines, databases, and load balancers.

| Property | Implication |
|----------|-------------|
| Usually **stateful** and **default-deny** | A good starting point |
| **Every resource can have its own rules** | Hundreds of small rule sets multiply the chances of a mistake |
| Rules change through an API or console click | Fast to change and easy to get wrong; infrastructure-as-code review helps |
| The **shared responsibility model** | The provider secures the platform; **you** secure your configurations, identities, and data |

### A uniquely cloud-specific attack surface: the metadata service

Cloud VMs can query an internal **instance metadata service** (on AWS, the link-local address `169.254.169.254`) to obtain configuration and **temporary credentials** for the role attached to the instance. Any flaw that lets an attacker make the server fetch an internal URL can turn into **credential theft**. A single resource with an overly permissive rule and broad role permissions can expose far more than the resource itself.

AWS's **IMDSv2** requires a session token obtained with a `PUT` request, which blocks most of these server-side request forgery paths.

---

## Case Spotlight: the Capital One Breach (2019)

| Step | What happened |
|------|---------------|
| 1. Misconfiguration | A **Web Application Firewall** in Capital One's AWS environment was misconfigured |
| 2. SSRF | An attacker exploited a **server-side request forgery (SSRF)** flaw, making the WAF send requests on her behalf |
| 3. Metadata | Through the WAF, she queried the **AWS metadata service** and retrieved **temporary credentials** for an **over-privileged IAM role** |
| 4. Exfiltration | With those credentials she listed and downloaded data from **700+ S3 storage buckets** |
| 5. Impact | About **106 million** customer records (US and Canada), including Social Security and bank account numbers |
| 6. Cost | An **$80 million** regulatory fine (OCC) and a **$190 million** class-action settlement |

**Root causes:** a misconfigured WAF, a role with far more permission than it needed (**least privilege** failure), and metadata access without IMDSv2. The attacker was caught partly because she discussed the breach online.

---

## VPNs: Encrypting Traffic in Transit

A **Virtual Private Network** wraps traffic in an **encrypted tunnel** between your device and a remote network, hiding its contents from everyone on the path in between.

```text
[Laptop] ═══════ encrypted tunnel over the untrusted internet ═══════ [VPN gateway] ── internal network
           (coffee-shop Wi-Fi, ISP, and others see only encrypted packets)
```

- A **key exchange** establishes a shared secret, then a **symmetric cipher** (AES or ChaCha20) encrypts the tunnel: the hybrid model from [01-05](01-05-rsa-public-key.md).
- **Common uses:** remote employees reaching internal systems; protecting traffic on untrusted public Wi-Fi; linking offices.

> [!IMPORTANT]
> A VPN protects data **in transit**. It says nothing about whether the **account** connecting to it should be trusted. Stolen VPN credentials without MFA are one of the most common ways ransomware gangs get in.

### VPN protocols compared

| Protocol | Characteristics | Trade-off |
|----------|-----------------|-----------|
| **IPsec** (with IKEv2) | Long-established standard, built into most OSes and network gear; works at the network layer | Flexible but **notoriously complex to configure correctly** |
| **OpenVPN** | Open-source, TLS-based, highly configurable, battle-tested | Large codebase; typically slower |
| **WireGuard** | Modern, about **4,000 lines** of code, fixed modern cryptography (ChaCha20, Curve25519) | Faster and **far easier to audit**; fewer knobs |

A smaller, simpler codebase isn't just elegant: **fewer lines of security-critical code means fewer places for a serious bug to hide.** For a small organization with no dedicated security staff, WireGuard's simplicity (or a managed VPN service) usually beats a hand-configured IPsec deployment.

### Site-to-site vs. remote-access

| | Site-to-site VPN | Remote-access VPN |
|---|---|---|
| Connects | **Two whole networks** (branch ↔ headquarters) | **One device** to a network |
| Always on? | Yes, between gateways | When the user connects |
| Risk | Compromise one site's edge and you may inherit trust across the whole link | Each device and account is a potential entry point |

### Split tunneling: convenience vs. risk

| | Full tunnel | Split tunnel |
|---|---|---|
| Routing | **All** traffic goes through the VPN | Only corporate traffic uses the VPN; the rest goes direct to the internet |
| Performance | Slower; video calls detour through HQ | Faster; less VPN load |
| Visibility | Corporate filtering sees everything | Internet traffic bypasses corporate controls |
| Risk | Lower | The device is **trusted on the internal network and directly exposed to the internet at once** |

If a split-tunneled device is compromised through its unprotected internet traffic, the VPN tunnel becomes a **ready-made bridge** into the internal network.

---

## Quick Reference

| Concept | Key point |
|---------|-----------|
| Security group | Per-resource, stateful, default-deny cloud firewall |
| Shared responsibility | Provider secures the cloud; you secure what you put in it |
| Metadata service | Hands out temporary credentials; SSRF target; use IMDSv2 |
| Capital One | WAF misconfig → SSRF → metadata creds → 106M records |
| VPN | Encrypted tunnel; protects transit, not identity |
| WireGuard | Small, modern, auditable |
| Split tunneling | Performance gain, bridging risk |

## Common Mistakes

- Assuming the cloud provider is responsible for your bucket permissions.
- Believing a VPN makes a compromised account safe.
- Treating site-to-site links as fully trusted.
- Forgetting egress: Capital One's data left through allowed channels.

---

> **Exercises:** [05 · Network Security exercises](../02-exercises/05-network-security-exe.md)

---

⬅️ Previous: [05-02: Firewalls: Types, Rules & Misconfigurations](05-02-firewalls.md)
➡️ Next: [05-04: TLS, HSTS, DNSSEC & Wi-Fi Security](05-04-traffic-encryption-and-wifi.md)
