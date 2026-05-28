<!-- generated from: multiple -->

# Golden Ticket

A **Golden Ticket** attack forges a Kerberos **Ticket Granting Ticket (TGT)** signed with the **KRBTGT account hash**. Because every TGT in the domain is signed by KRBTGT, an attacker who possesses that hash can mint TGTs for any user, with any group membership, and with arbitrary lifetimes.

## Prerequisite
The attacker must obtain the **KRBTGT account hash**. This is a domain-wide secret that lives on Domain Controllers, so a Golden Ticket attack implies the attacker has already achieved domain compromise. See [Active_Directory_and_Kerberos](Active_Directory_and_Kerberos.md) for the role of KRBTGT.

## Why It Is Severe
- The forged TGT does not require a real authentication round-trip - the attacker mints it locally
- Group memberships can be arbitrary, so the ticket can carry Domain Admin authority even for an unprivileged source user
- The default lifetime can be set to years, providing long-term persistence
- Mitigation requires resetting the KRBTGT password **twice** to invalidate cached signing keys

## Tooling
- [Mimikatz](Mimikatz.md) `kerberos::golden` - the original implementation
- **Rubeus** - equivalent capability from a managed-code attack toolkit

## Defensive Mechanisms
- **Credential Guard** and other LSASS protections raise the cost of stealing KRBTGT
- Tier-0 isolation of Domain Controllers
- Periodic KRBTGT rotation (twice consecutively to fully invalidate)
- See [Windows_Authentication_Attacks](Windows_Authentication_Attacks.md) for the broader defensive picture

## Related Concepts
- [Active_Directory_and_Kerberos](Active_Directory_and_Kerberos.md)
- [Windows_Authentication_Attacks](Windows_Authentication_Attacks.md)
- [Mimikatz](Mimikatz.md)
