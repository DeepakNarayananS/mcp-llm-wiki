<!-- generated from: multiple -->

# Mimikatz

**Mimikatz** is the canonical credential-theft tool for Windows. It is repeatedly cited across the source material as the tool of choice for extracting hashes and Kerberos tickets from memory, and as a high-priority detection target for both EDR and SIEM products.

## What It Is Used For
- Extracting **NTLM hashes** from LSASS memory - the credential source that enables [Pass the Hash](Pass_the_Hash_and_Lateral_Movement.md)
- Dumping plaintext credentials when WDigest or other legacy providers are present
- Forging [Golden Tickets](Golden_Ticket.md) (`kerberos::golden`)
- Exporting and re-injecting Kerberos tickets for [Pass the Ticket](Windows_Authentication_Attacks.md)
- Operating on `lsadump` to read SAM, LSA secrets, and replicated DC data (DCSync)

## Why It Is a Detection Priority
Because Mimikatz is the bridge between local administrative access on a single host and domain-wide compromise, every defensive control surface treats it as a marquee detection:

- [Endpoint_Detection_and_Response](Endpoint_Detection_and_Response.md) products specifically call out Mimikatz execution and LSASS access patterns
- [SIEM_and_Threat_Detection](SIEM_and_Threat_Detection.md) rules correlate Mimikatz-style behavior with downstream lateral movement signals (e.g. Event ID 4624 anomalies)
- [Credential Dumping](Credential_Dumping.md) detection chains generally start from LSASS handle opens

## Defensive Mechanisms
- **Credential Guard** - isolates LSA secrets in a VBS-protected process, blocking standard Mimikatz paths
- **EDR memory monitoring** - blocks suspicious handle opens on `lsass.exe`
- **Multi-factor Authentication** - reduces the value of any extracted hash by breaking the password-only trust model

## Related Concepts
- [Pass_the_Hash_and_Lateral_Movement](Pass_the_Hash_and_Lateral_Movement.md)
- [Golden_Ticket](Golden_Ticket.md)
- [Windows_Authentication_Attacks](Windows_Authentication_Attacks.md)
- [Credential_Dumping](Credential_Dumping.md)
- [Endpoint_Detection_and_Response](Endpoint_Detection_and_Response.md)
