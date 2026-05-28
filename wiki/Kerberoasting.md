<!-- generated from: multiple -->

# Kerberoasting

**Kerberoasting** is a Kerberos-abuse attack that extracts the password hash of a service account by exploiting the way **Service Principal Names (SPNs)** are bound to accounts in Active Directory.

## How It Works
Any authenticated domain user can request a Kerberos service ticket for any SPN. That ticket is encrypted with the hash of the account behind the SPN, so an attacker who has captured the ticket can take it offline and crack it without further interaction with the domain.

This makes service accounts that are bound to SPNs and protected by weak passwords a high-value target.

## Why Service Accounts Are Targeted
- They are the accounts referenced by [Service Principal Names (SPNs)](Active_Directory_and_Kerberos.md) - which is what makes them roastable
- Their passwords are often long-lived and rarely rotated
- They frequently hold elevated privileges across multiple systems

## Detection
- **Event ID 4769** - "A Kerberos service ticket was requested" - is the primary signal. See [SIEM_and_Threat_Detection](SIEM_and_Threat_Detection.md) for correlation patterns
- High volumes of 4769 events from one principal, especially with **RC4-HMAC** encryption (which produces the most crackable hash format), are characteristic
- EDR products may also flag the offline-cracking activity if it occurs on a managed endpoint - see [Endpoint_Detection_and_Response](Endpoint_Detection_and_Response.md)

## Tooling
- **Rubeus** - native Kerberoasting from a domain context (`rubeus kerberoast`)
- **Impacket** `GetUserSPNs.py` - requests service tickets over the wire from a non-Windows attacker host
- [Mimikatz](Mimikatz.md) - in-memory Kerberos manipulation more generally

## Related Concepts
- [Active_Directory_and_Kerberos](Active_Directory_and_Kerberos.md)
- [Windows_Authentication_Attacks](Windows_Authentication_Attacks.md)
- [SIEM_and_Threat_Detection](SIEM_and_Threat_Detection.md)
