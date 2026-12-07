# 05 · Exercises: Network Security

> **Notes reference:** [05-01](../01-notes/05-01-networking-for-security.md) · [05-02](../01-notes/05-02-firewalls.md) · [05-03](../01-notes/05-03-cloud-security-and-vpns.md) · [05-04](../01-notes/05-04-traffic-encryption-and-wifi.md) · [05-05](../01-notes/05-05-segmentation-and-monitoring.md)

---

## Q1: Ports you should know

Give the service for each port and say whether it should normally be reachable from the internet.

`22, 23, 25, 53, 80, 443, 445, 3389`

**Solution**

| Port | Service | Internet-facing? |
|------|---------|------------------|
| 22 | SSH | Only for specific admin IPs or via VPN or bastion |
| 23 | Telnet | **Never.** Plaintext; replace with SSH |
| 25 | SMTP | Only on mail servers |
| 53 | DNS | Only on authoritative DNS servers |
| 80 | HTTP | Web servers, usually just to redirect to 443 |
| 443 | HTTPS | Yes, for public web services |
| 445 | SMB | **Never.** WannaCry spread over it |
| 3389 | RDP | **Never** directly; a top ransomware entry point; put it behind VPN and MFA |

---

## Q2: Subnetting for segmentation

1. Split `192.168.10.0/24` into four equal subnets. Give each network, broadcast, and usable host count.
2. A campus needs 8 equal segments from `10.0.0.0/23`. What prefix length, and what are the networks?
3. Is `172.20.5.9` a private address?

**Solution**

```text
1.  4 subnets → borrow 2 bits → /26 (64 addresses, 62 usable)
    192.168.10.0/26     broadcast .63      hosts .1–.62
    192.168.10.64/26    broadcast .127     hosts .65–.126
    192.168.10.128/26   broadcast .191     hosts .129–.190
    192.168.10.192/26   broadcast .255     hosts .193–.254

2.  /23 has 512 addresses; 8 segments → 64 each → /26
    10.0.0.0/26   10.0.0.64/26   10.0.0.128/26   10.0.0.192/26
    10.0.1.0/26   10.0.1.64/26   10.0.1.128/26   10.0.1.192/26

3.  Yes. 172.16.0.0/12 spans 172.16.0.0 – 172.31.255.255.
```

Segments like these become **security zones** (staff, servers, guests, IoT), with firewall rules between them.

---

## Q3: Evaluate a firewall rule set

Rules are checked **top-down, first match wins**:

```text
#  action  proto  source           destination     port
1  allow   tcp    any              10.0.1.10       443
2  allow   tcp    10.0.2.0/24      10.0.1.20       22
3  deny    tcp    any              10.0.1.0/24     22
4  allow   tcp    10.0.2.15        10.0.1.30       22
5  deny    any    any              any             any
```

Which rule decides each packet?

1. `203.0.113.5 → 10.0.1.10:443`
2. `10.0.2.40 → 10.0.1.20:22`
3. `198.51.100.7 → 10.0.1.20:22`
4. `10.0.2.15 → 10.0.1.30:22`
5. `10.0.2.40 → 10.0.1.10:3389`

What's wrong with this rule set?

**Solution**

```text
1. rule 1 → ALLOW (public HTTPS to the web server)
2. rule 2 → ALLOW (admin subnet SSH to server .20)
3. rule 3 → DENY  (outsider SSH)
4. rule 3 → DENY  ← rule 4 never gets a chance
5. rule 5 → DENY  (default deny)
```

**Rule 4 is shadowed:** rule 3 already matches everything rule 4 would match, so rule 4 can never fire. The admin at `10.0.2.15` is silently blocked from `.30`. **Fix:** move rule 4 above rule 3, putting specific rules before general ones. [Project 06](../04-projects/06-firewall-rule-analyzer/README.md) automates this check.

---

## Q4: Stateless vs stateful

A stateless packet filter allows inbound TCP to port 443. Why does the admin also need an outbound rule for the replies, and how does a stateful firewall change that?

**Solution**

A **stateless** filter judges every packet alone. Replies go from port 443 to a random high client port, so they need their own **outbound** rule, usually "allow established-looking traffic to ports 1024–65535". That's broad and easy to abuse with crafted packets. A **stateful** firewall keeps a **connection table**: once it has allowed the inbound SYN, it automatically allows the matching return traffic and drops packets that don't belong to a known connection.

---

## Q5: Cloud security group review

A cloud VM's security group shows:

```text
inbound  tcp 22    0.0.0.0/0
inbound  tcp 443   0.0.0.0/0
inbound  tcp 5432  0.0.0.0/0      (PostgreSQL)
outbound all       0.0.0.0/0
```

Identify the problems and propose a fix.

**Solution**

- **SSH from anywhere:** constant brute-force exposure. Restrict to the admin IP or VPN range, or use a bastion or session manager.
- **Database open to the internet:** the classic breach pattern. Allow 5432 **only from the app tier's security group**.
- **Unrestricted outbound:** gives malware an easy C2 and exfiltration path. Limit egress to needed destinations.

Under the **shared-responsibility** model, the provider secures the platform; these rules are the **customer's** job. The Capital One breach (2019) began with a misconfiguration on the customer side.

---

## Q6: VPN choices

1. What's the difference between site-to-site and remote-access VPNs?
2. IPsec or TLS-based VPN: which runs more easily through restrictive hotel Wi-Fi, and why?
3. What risk does **split tunneling** introduce?

**Solution**

1. **Site-to-site** links two networks (gateway to gateway, always on). **Remote access** connects one user's device into the organization's network.
2. **TLS/SSL VPNs** run over TCP or UDP 443, which nearly every network allows. IPsec needs UDP 500/4500 and ESP, which are sometimes blocked.
3. With split tunneling, only corporate traffic uses the tunnel while other traffic goes straight to the internet. A compromised device then **bridges** the open internet and the corporate network, and the organization loses visibility of that traffic.

---

## Q7: Wi-Fi and transport security

1. Why is WPA2-Personal with a weak passphrase vulnerable offline, and what does WPA3 change?
2. What does HSTS prevent?

**Solution**

1. An attacker who captures the WPA2 **4-way handshake** can test passphrase guesses **offline** at GPU speed. WPA3-Personal uses **SAE** (Simultaneous Authentication of Equals), which forces every guess to be an **online** interaction with the access point, and adds **forward secrecy**.
2. **HSTS** tells the browser to use **HTTPS only** for the domain, so an attacker on the network can't **SSL-strip** the user down to plain HTTP. Preloading covers even the first visit.

---

## Q8: Design a segmented network

A 60-person company has a public website, an internal file server, staff laptops, guest Wi-Fi, and IP cameras. Sketch the zones and the key rules between them.

**Solution**

```text
Internet ──► [ Edge firewall ]
                  │
     ┌────────────┼──────────────┬───────────────┬──────────────┐
   DMZ          Staff          Servers          Guest          IoT/Cameras
 web server    laptops        file server     internet only    NVR only
```

| From → To | Rule |
|-----------|------|
| Internet → DMZ | Allow 443 only |
| DMZ → Servers | Deny (or only the specific app port the website needs) |
| Staff → Servers | Allow SMB/HTTPS to the file server; MFA for admin access |
| Guest → anything internal | **Deny**; internet only |
| IoT → anything | Deny except camera → NVR; no internet |
| Any → Any | Default deny, logged |

Add **IDS/IPS** at the edge, send logs to a **SIEM**, and move toward **zero trust**: verify every request by identity and device posture, not by network location.

---

⬅️ Previous: [04 · Exercises: Threats & Attacks](04-threats-and-attacks-exe.md)
➡️ Next: [06 · Exercises: Malware & Incident Response](06-malware-incident-response-exe.md)
