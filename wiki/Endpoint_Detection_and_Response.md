<!-- generated from: 04_Endpoint_Detection_and_Response.pdf -->

# Endpoint Detection and Response

**Endpoint Detection and Response (EDR)** tools monitor activity on endpoints and detect malicious behavior in near-real-time. EDR is endpoint-centric and complementary to network-centric and log-centric controls.

## Common Capabilities
- **Process monitoring** - parent/child relationships, command lines, image loads
- **Behavioral analytics** - flagging anomalies against learned baselines
- **Memory analysis** - inspection of running processes for injected code or credential theft
- **Threat hunting** - operator-driven querying over recorded telemetry

## What EDR Often Detects
- [Mimikatz](Mimikatz.md) execution (signature, behavior, or memory access patterns)
- **PowerShell abuse** - encoded commands, AMSI bypass attempts, suspicious cmdlets
- **LSASS dumping** - the canonical step before [Pass the Hash](Pass_the_Hash_and_Lateral_Movement.md)
- **Persistence mechanisms** - run keys, services, scheduled tasks, WMI subscriptions

## Important Concepts
- **YARA Rules** - pattern matching for files and memory
- **Threat Intelligence** - external indicators feeding detection content
- **IOC Detection** - matching observed artifacts against known-bad indicators

## Integration
EDR solutions integrate with [SIEM platforms](SIEM_and_Threat_Detection.md) for centralized visibility, allowing endpoint detections to be correlated with network and identity events.

## Related Concepts
- [SIEM_and_Threat_Detection](SIEM_and_Threat_Detection.md)
- [Pass_the_Hash_and_Lateral_Movement](Pass_the_Hash_and_Lateral_Movement.md)
- [Mimikatz](Mimikatz.md)
- [Credential_Dumping](Credential_Dumping.md)
