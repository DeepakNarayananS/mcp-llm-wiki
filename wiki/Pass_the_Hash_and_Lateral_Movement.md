<!-- generated from: 02_Pass_the_Hash_and_Lateral_Movement.pdf -->

# Pass the Hash and Lateral Movement

**Pass the Hash (PtH)** is a lateral movement technique in which an attacker authenticates to a remote host by reusing a captured **NTLM hash** instead of the plaintext password. Because NTLM treats the hash itself as the credential, knowledge of the hash is sufficient to impersonate the user.

## Common Delivery Channels
Attackers typically combine PtH with one of:
- **PsExec** - remote service execution over SMB
- **SMB** - native file/printer sharing protocol used to relay authenticated sessions
- **WMI** - Windows Management Instrumentation for remote command execution
- **Remote PowerShell** - WinRM-based remote shells

## Prerequisites and Related Concepts
- **NTLM Authentication** - the underlying protocol whose challenge/response design enables hash replay
- [Credential Dumping](Credential_Dumping.md) - the upstream step that produces the hash
- **LSASS Memory Access** - the local subsystem from which credentials are most commonly extracted
- [Mimikatz](Mimikatz.md) is the canonical tool for extracting hashes from LSASS memory

## Detection
- Monitor **Event ID 4624** (logon) for unusual logon types and source workstations
- Detect **abnormal SMB traffic** between endpoints, especially admin shares (`ADMIN$`, `C$`)
- Analyze **PowerShell logs** for remoting and obfuscated payloads

## Related Concepts
- [Windows_Authentication_Attacks](Windows_Authentication_Attacks.md)
- [Credential_Dumping](Credential_Dumping.md)
- [Mimikatz](Mimikatz.md)
- [SIEM_and_Threat_Detection](SIEM_and_Threat_Detection.md)
- [Endpoint_Detection_and_Response](Endpoint_Detection_and_Response.md)
