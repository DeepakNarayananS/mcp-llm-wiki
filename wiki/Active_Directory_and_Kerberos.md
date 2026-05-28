<!-- generated from: 01_Active_Directory_and_Kerberos.pdf -->

# Active Directory and Kerberos

Active Directory (AD) is Microsoft's centralized identity and authentication platform. Kerberos is the default authentication protocol used in AD environments and issues **Ticket Granting Tickets (TGT)** and **Service Tickets** to authenticated principals.

## Key Concepts
- **Domain Controllers** - servers that host the AD database and respond to authentication requests
- **Service Principal Names (SPNs)** - identifiers that tie services to accounts; abused by Kerberoasting
- **LDAP** - directory query protocol used to read AD objects
- **Group Policy Objects (GPOs)** - centralized configuration delivery for AD-joined hosts
- **KRBTGT account** - the krbtgt key signs every TGT; its hash is the root of trust for Kerberos in the domain

## Related Attacks
- [Kerberoasting](Kerberoasting.md) - extracts hashes of service accounts by abusing SPNs
- [Golden Ticket](Golden_Ticket.md) - forged TGTs created with the KRBTGT account hash
- **Pass the Ticket** - reuses a stolen TGT or service ticket on another host

## Related Concepts
- [Windows_Authentication_Attacks](Windows_Authentication_Attacks.md)
- [Kerberoasting](Kerberoasting.md)
- [Golden_Ticket](Golden_Ticket.md)
