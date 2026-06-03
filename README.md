# TelcoSec Academy - https://app.telcosec.net/

# TelcoSec Wordlists

A comprehensive, curated repository of telecommunications-focused security wordlists, credentials, identifiers, and utility scripts for penetration testers and cellular security researchers auditing RAN (Radio Access Network), Core Networks (5G/4G/3G/2G), IMS/SIP, SIM OTA, and telecom-grade hardware.

> [!WARNING]
> This repository is intended for authorized security testing, research, and educational purposes only. Do not use these assets to perform unauthorized actions against public operator networks or infrastructure.

---

## 🎓 TelcoSec Academy

Accelerate your cellular security engineering skills with structured, hands-on training from the industry experts. Master 5G Core, SS7/Diameter signalling, and RAN air interface vulnerabilities using virtual lab sandboxes.

*   **Portal Link**: [app.telcosec.net](https://app.telcosec.net/) (or [academy.telcosec.net](https://academy.telcosec.net/))
*   **Start Learning**: Join and access free modules directly at [TelcoSec Register](https://community.telcosec.net/register)

---

## 🌐 TelcoSec Community Hub

The central gathering place for mobile security researchers. Connect, collaborate, and access our platforms:

*   **Central Hub Portal**: [community.telcosec.net](https://community.telcosec.net/)
*   **💬 Discord Server**: Join our active discussions and lab setups on [Discord](https://discord.gg/RykzXTQFXF)
*   **✉️ Technical Substack**: Subscribe to monthly technical cellular security advisories at [TelcoSec Substack](https://telcosec.substack.com/)
*   **📺 YouTube Channel**: Watch lab walkthroughs and tutorials on [YouTube](https://www.youtube.com/@Telecom-Security)
*   **🚩 CTF Platform**: Test your cellular auditing skills on our [CTF Portal](https://ctf.telcosec.net/)
*   **🛠️ Calculators & Tools**: Access online cellular protocol calculators at [calculators.telcosec.net](https://calculators.telcosec.net/) and tools at [tools.telcosec.net](https://tools.telcosec.net/)
*   **🔗 Official Updates**: Follow us on [LinkedIn](https://www.linkedin.com/company/telco-sec) and connect with the founder [Ruben Silva](https://www.linkedin.com/in/ruben-silva85/)
*   **🐙 Open-Source Projects**: Check out our code repositories at [GitHub (TelcoSec)](https://github.com/TelcoSec) and [GitHub (TelcoSec Labs)](https://github.com/TelcoSec-Labs)

---

## Repository Structure

The wordlists and scripts are organized into the following categories:

```
├── apns/                      # Access Point Names for mobile network auditing
│   ├── apn-global-common.txt  # Most common global APNs
│   ├── apn-operators.txt      # Operator-specific APN naming conventions
│   └── apn-iot-m2m.txt        # APNs dedicated to IoT/M2M and industrial cellular devices
├── credentials/               # Default credentials for telco infrastructure
│   ├── core-network.txt       # 5G/4G core elements (AMF, SMF, MME, HSS, etc.)
│   ├── ran-elements.txt       # Radio Access Network elements (gNB, eNB, Femtocells, RNC)
│   ├── voip-sip.txt           # SIP Proxies, VoIP Gateways, and IP-PBXs
│   ├── telco-hardware.csv     # Structured vendor hardware defaults (Ericsson, Huawei, Nokia, ZTE, Cisco)
│   └── sim/
│       └── sim-ota-test-keys.txt # Default cryptokeys used in SIM/eSIM OTA servers and cards
├── protocols/                 # Protocol-specific brute force and discovery lists
│   ├── sip-extensions.txt     # Common extension numbers/patterns for SIP scanning
│   ├── sip-usernames.txt      # Typical SIP usernames and service numbers
│   ├── ussd-shortcodes.txt    # Common USSD / short codes used by carriers
│   ├── gtp/
│   │   ├── gtp-ie-fuzzing.txt # Information Element fuzzing payloads for GTP-C
│   │   └── gtp-teid-bruteforce.txt # Boundary and hex values for TEID brute-force
│   ├── signaling/
│   │   ├── diameter-avps.txt  # Command and AVP lists for Diameter interface auditing
│   │   ├── ss7-global-titles.txt # Typical format variations of Global Titles (GTs)
│   │   └── ss7-point-codes.txt # OPC/DPC ranges for SS7 routing emulation
│   └── sms/
│       ├── smpp-system-ids.txt # Common SMPP system logins and system types
│       └── sms-pdu-payloads.txt # Silent SMS, Flash SMS, WAP Push, and STK triggers
├── plmns/                     # Network identifiers for cellular roaming and emulation
│   ├── mcc-mnc-list.txt       # Combined MCC-MNC combinations (PLMN IDs)
│   └── imsi-prefixes.txt      # Top operator IMSI prefixes (MCC + MNC)
└── scripts/                   # Utilities for list generation and processing
    ├── apn_permutator.py      # Script to generate APN permutations from operator names
    └── imsi_generator.py      # Script to generate valid IMSI ranges for simulation
```

---

## Utility Scripts

### 1. APN Permutator
Generate permutations of APN naming patterns for a given operator or country.

**Usage:**
```bash
python scripts/apn_permutator.py --operator telekom --mcc 262 --mnc 01 --output custom_apns.txt
```

### 2. IMSI Generator
Generate sequential or randomized IMSIs given an MCC, MNC, and MSIN range for testing routing or database configurations.

**Usage:**
```bash
python scripts/imsi_generator.py --mcc 262 --mnc 01 --start 000000001 --count 100 --output test_imsis.txt
```

---

## Security Guidelines and Disclaimer
Ensure all assessments are conducted with explicit, written authorization from the target network operator. Improper use of these files (e.g., transmitting invalid GTP packets or executing unauthorized SS7 signaling) can cause service disruptions on live networks.