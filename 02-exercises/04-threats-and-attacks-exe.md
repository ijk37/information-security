# 04 · Exercises: Threats & Attacks

> **Notes reference:** [04-01](../01-notes/04-01-threat-landscape.md) · [04-02](../01-notes/04-02-malware-and-social-engineering.md) · [04-03](../01-notes/04-03-network-and-credential-attacks.md) · [04-04](../01-notes/04-04-web-advanced-insider-threats.md)

---

## Q1: Threat, vulnerability, exploit, or risk?

Label each item.

1. An unpatched VPN appliance with a published flaw
2. A criminal group that targets hospitals with ransomware
3. A script that sends a crafted packet to take over that VPN appliance
4. "There's a 30% chance per year that ransomware disrupts patient scheduling for a week"

**Solution**

```text
1. vulnerability: a weakness
2. threat (threat actor): something that could cause harm
3. exploit: the means of using the weakness
4. risk: likelihood × impact of a threat exploiting a vulnerability
```

---

## Q2: Map attacks to the CIA triad

Which property (or properties) does each attack primarily violate?

1. Ransomware encrypts file servers
2. "Double extortion" ransomware also leaks the files
3. A man-in-the-middle changes the account number in a payment instruction
4. A DDoS knocks the online store offline
5. A database of customer records is posted publicly
6. A website is defaced

**Solution**

```text
1. Availability       2. Availability + Confidentiality      3. Integrity
4. Availability       5. Confidentiality                     6. Integrity (and reputation)
```

---

## Q3: Threat actors

Match each actor to the most typical motive: **financial gain, ideology, espionage, revenge or grievance, curiosity or status**.

1. Nation-state APT
2. Hacktivist
3. Ransomware affiliate
4. Disgruntled former employee
5. Script kiddie

**Solution**

```text
1. espionage (and sabotage)    2. ideology    3. financial gain
4. revenge or grievance        5. curiosity or status
```

---

## Q4: The kill chain

Put the Lockheed Martin Cyber Kill Chain stages in order, and say where **MFA** and **egress filtering** would break the chain.

*Installation, Reconnaissance, Actions on Objectives, Delivery, Weaponization, Command & Control, Exploitation*

**Solution**

```text
1 Reconnaissance → 2 Weaponization → 3 Delivery → 4 Exploitation
→ 5 Installation → 6 Command & Control → 7 Actions on Objectives
```

- **MFA** breaks it at **Exploitation** (and lateral movement): a phished password alone doesn't grant access.
- **Egress filtering** breaks it at **Command & Control**: the implant can't reach the attacker's server.

The earlier you break the chain, the cheaper the incident.

---

## Q5: Spot the phish

An email reads:

> **From:** IT Service Desk &lt;helpdesk@micros0ft-support.co&gt;
> **Subject:** URGENT: Mailbox will be deleted in 2 hours
> Your mailbox exceeded quota. Verify your credentials now to avoid permanent deletion: `http://bit.ly/…`

List at least five red flags and the correct response.

**Solution**

- **Look-alike sender domain** (`micros0ft`, digit zero; `.co`).
- **Urgency and threat** ("2 hours", "permanent deletion").
- **Credential request** via a link; real IT doesn't ask for your password.
- **Shortened URL** hiding the destination.
- **Generic greeting**, no personal details.
- Mismatch with how your organization normally communicates.

**Response:** don't click; **report** it using the phish-report button or to the security team; if you already entered your password, report immediately and change it, since speed matters.

---

## Q6: SQL injection

A login query is built like this:

```python
query = "SELECT * FROM users WHERE name = '" + user + "' AND pw = '" + pw + "'"
```

1. What query runs if the attacker enters `admin' --` as the username?
2. Rewrite it safely.

**Solution**

```sql
SELECT * FROM users WHERE name = 'admin' --' AND pw = '...'
```

The `--` starts a comment, so the password check disappears and the attacker logs in as `admin`. The root cause is mixing **code and data** in one string.

```python
cur.execute("SELECT * FROM users WHERE name = ? AND pw_hash = ?", (user, pw_hash))
```

**Parameterized queries** send data separately from the SQL, so input can never change the query's structure. Add least-privilege database accounts and a WAF as extra layers, and never store plaintext passwords.

---

## Q7: XSS

1. What's the difference between **stored** and **reflected** XSS?
2. Name two defences.

**Solution**

1. **Stored:** the malicious script is saved on the server (a comment or profile field) and runs for **every** visitor. **Reflected:** the script arrives in a crafted link or request and is echoed back in that one response, so the victim must be lured to the link.
2. **Context-aware output encoding** (turn `<` into `&lt;`), a strict **Content Security Policy**, input validation, and **`HttpOnly`** session cookies so stolen script access can't read them.

---

## Q8: Amplification DDoS

An attacker sends **60-byte** spoofed DNS queries that each trigger a **3,000-byte** response to the victim.

1. What's the amplification factor?
2. How much attack traffic hits the victim if the attacker sends 2 Gbps of queries?
3. Name two mitigations.

**Solution**

```text
1.  3000 / 60 = 50×
2.  2 Gbps × 50 = 100 Gbps at the victim
```

3. **Upstream DDoS scrubbing / CDN** absorption, **BCP 38 ingress filtering** (ISPs drop spoofed source addresses), closing **open resolvers**, and rate limiting.

---

## Q9: Insider threats

A database administrator who was passed over for promotion starts downloading large customer extracts at 2 a.m. Which controls would **prevent**, **detect**, and **limit** this?

**Solution**

| Goal | Control |
|------|---------|
| Prevent | **Least privilege** and need-to-know on bulk exports; **separation of duties** (DBA ≠ data owner); approval workflow for large extracts |
| Detect | **User behavior analytics** (unusual time and volume); **DLP** alerts; database activity monitoring that the DBA can't disable |
| Limit | Data **masking** or tokenization; quick **offboarding**; logs protected from the insider's own tampering |

Watch for behavioural indicators too (grievance, policy violations), handled with HR and legal rather than by security alone.

---

⬅️ Previous: [03 · Exercises: Authentication](03-authentication-exe.md)
➡️ Next: [05 · Exercises: Network Security](05-network-security-exe.md)
