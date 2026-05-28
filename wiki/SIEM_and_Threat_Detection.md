<!-- generated from: 03_SIEM_and_Threat_Detection.pdf -->

# SIEM and Threat Detection

**Security Information and Event Management (SIEM)** platforms aggregate logs from infrastructure, endpoints, and security devices into a single searchable store, enabling correlation rules to fire on multi-source patterns of attack.

## Common Use Cases
- Detect [Kerberoasting](Kerberoasting.md)
- Detect lateral movement (e.g. [Pass the Hash](Pass_the_Hash_and_Lateral_Movement.md))
- Detect brute force attacks
- Detect PowerShell abuse

## Important Log Sources
- **Windows Event Logs** - native authentication, process, and policy events
- **Sysmon** - System Monitor; richer process, network, and file telemetry than the default channel
- **Firewall Logs** - perimeter and east-west traffic flow
- **EDR Telemetry** - see [Endpoint_Detection_and_Response](Endpoint_Detection_and_Response.md)

## Platforms
- **Splunk** and **Microsoft Sentinel** are widely used SIEM platforms.

## Correlation Examples
- **Event ID 4769** (Kerberos service ticket request) may indicate Kerberoasting, especially when paired with weak encryption types (RC4) and non-standard SPNs
- Multiple **failed logons** clustered against one account or from one source may indicate brute force

## Related Technologies
- **Sysmon** - host-based event source
- **Sigma Rules** - vendor-neutral detection rule format
- **MITRE ATT&CK** - taxonomy of adversary techniques used to organize detections

## Related Concepts
- [Endpoint_Detection_and_Response](Endpoint_Detection_and_Response.md)
- [Pass_the_Hash_and_Lateral_Movement](Pass_the_Hash_and_Lateral_Movement.md)
- [Kerberoasting](Kerberoasting.md)
