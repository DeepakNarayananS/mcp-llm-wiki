<!-- generated from: 05_Windows_Authentication_Attacks.pdf -->

# Windows Authentication Attacks

Windows authentication attacks target the two protocols Windows uses to verify identity: **NTLM** and **Kerberos**. The shared theme across these attacks is that the protocol secret (a hash, a ticket, or a key) is treated as the credential, so possession of that secret is sufficient to authenticate.

## Common Attacks
- [Pass the Hash](Pass_the_Hash_and_Lateral_Movement.md) - reuse an NTLM hash to authenticate as the victim
- **Pass the Ticket** - reuse a stolen Kerberos TGT or service ticket
- [Kerberoasting](Kerberoasting.md) - request service tickets for SPN-bound accounts and crack them offline
- [Golden Ticket](Golden_Ticket.md) - forge arbitrary TGTs using the KRBTGT account hash
- **Silver Ticket** - forge a service ticket using the target service account's hash; narrower scope than a Golden Ticket but stealthier

## Attack Tooling
- [Mimikatz](Mimikatz.md) - extracts credentials and tickets from LSASS and forges Kerberos tickets
- **Rubeus** - C# toolkit focused on Kerberos abuse (ASREPRoasting, Kerberoasting, ticket manipulation)
- **Impacket** - Python suite implementing many of the same primitives over the wire

## Frequent Targets
- **Domain Controllers** - hold the KRBTGT secret and the full identity store
- **Service Accounts** - typically have weak, long-lived passwords and elevated rights
- **LSASS Memory** - the in-process store from which credentials are dumped

## Defensive Mechanisms
- **Credential Guard** - VBS-protected isolation of LSA secrets, blocking standard LSASS dumping
- **EDR Monitoring** - see [Endpoint_Detection_and_Response](Endpoint_Detection_and_Response.md)
- **SIEM Correlation** - see [SIEM_and_Threat_Detection](SIEM_and_Threat_Detection.md)
- **Multi-factor Authentication** - mitigates password-only and hash-only attack paths

## Related Concepts
- [Active_Directory_and_Kerberos](Active_Directory_and_Kerberos.md)
- [Pass_the_Hash_and_Lateral_Movement](Pass_the_Hash_and_Lateral_Movement.md)
- [Kerberoasting](Kerberoasting.md)
- [Golden_Ticket](Golden_Ticket.md)
- [Mimikatz](Mimikatz.md)
- [Credential_Dumping](Credential_Dumping.md)
