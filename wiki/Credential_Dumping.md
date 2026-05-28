<!-- generated from: multiple -->

# Credential Dumping

**Credential Dumping** is the umbrella for techniques that extract authentication material - hashes, tickets, plaintext passwords, or domain replication data - from a compromised host. It is the upstream prerequisite for most lateral movement and persistence in Windows networks.

## Why It Matters
Credential dumping is the hinge between *local* compromise of one machine and *domain-wide* compromise. Without dumped credentials, an attacker who lands on a workstation can do little beyond that single host. With them, attacks like [Pass the Hash](Pass_the_Hash_and_Lateral_Movement.md), [Pass the Ticket](Windows_Authentication_Attacks.md), and [Golden Ticket](Golden_Ticket.md) become possible.

## Where Credentials Live
- **LSASS memory** - the most common target; cached credentials, hashes, and Kerberos tickets for currently logged-on users
- **SAM database** - local account hashes
- **NTDS.dit** - the AD database on Domain Controllers; replicated via DCSync
- **LSA secrets** - service account passwords, DPAPI master keys

## Common Tools
- [Mimikatz](Mimikatz.md) - the reference implementation; covers LSASS, SAM, LSA, and DCSync
- **Rubeus** - Kerberos-specific extraction
- **Impacket** `secretsdump.py` - cross-platform alternative for SAM/LSA/NTDS extraction

## Detection Surface
- [Endpoint_Detection_and_Response](Endpoint_Detection_and_Response.md) products explicitly flag **LSASS dumping** as a high-priority behavior
- [SIEM_and_Threat_Detection](SIEM_and_Threat_Detection.md) correlations chain LSASS access with downstream authentication anomalies

## Mitigations
- **Credential Guard** - VBS-isolated LSA, blocking standard LSASS reads
- Restricting admin rights via tiered administration
- Disabling legacy plaintext providers (e.g. WDigest)
- See [Windows_Authentication_Attacks](Windows_Authentication_Attacks.md) for the broader defensive picture

## Related Concepts
- [Mimikatz](Mimikatz.md)
- [Pass_the_Hash_and_Lateral_Movement](Pass_the_Hash_and_Lateral_Movement.md)
- [Endpoint_Detection_and_Response](Endpoint_Detection_and_Response.md)
- [Windows_Authentication_Attacks](Windows_Authentication_Attacks.md)
