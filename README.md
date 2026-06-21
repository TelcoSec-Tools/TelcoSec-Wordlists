# TelcoSec Academy - https://app.telcosec.net/

# TelcoSec Wordlists

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)
[![Discord](https://img.shields.io/discord/1078696803730034688?color=7289da&label=Discord&logo=discord&logoColor=white)](https://discord.gg/RykzXTQFXF)

A comprehensive, curated repository of telecommunications-focused security wordlists, credentials, identifiers, and utility scripts for penetration testers and cellular security researchers auditing RAN (Radio Access Network), Core Networks (5G/4G/3G/2G), IMS/SIP, SIM OTA, and telecom-grade hardware.

> [!WARNING]
> This repository is intended for authorized security testing, research, and educational purposes only. Do not use these assets to perform unauthorized actions against public operator networks or infrastructure.

---

> [!IMPORTANT]
> 🎓 **Master Telecom Security with TelcoSec Academy**
> 
> Want to move beyond wordlists and learn how to execute real-world attacks against 5G Core, SS7, and RAN infrastructure?
> 
> **[TelcoSec Academy](https://app.telcosec.net/)** is the industry's leading platform for hands-on cellular security training. Gain access to virtual lab sandboxes and structured courses led by telecom experts.
> 
> 👉 **[Start Learning Today](https://app.telcosec.net/)** | 🆓 **[Try Free Modules](https://community.telcosec.net/register)**

> [!TIP]
> 🐧 **The Ultimate Auditing Environment: TelcoChisel OS**
> 
> Don't waste time configuring complex telecom tools. **[TelcoChisel OS](https://github.com/TelcoSec/TelcoChiselOS)** is our custom, open-source Linux distribution purpose-built for telecom penetration testers. It comes pre-loaded with every 5G, SS7, and RAN tool you need to maximize the effectiveness of these wordlists!

---

## TelcoSec Community Hub

The central gathering place for mobile security researchers. Connect, collaborate, and access our platforms:

*   **Central Hub Portal**: [community.telcosec.net](https://community.telcosec.net/)
*   **Discord Server**: Join our active discussions and lab setups on [Discord](https://discord.gg/RykzXTQFXF)
*   **Technical Substack**: Subscribe to monthly technical cellular security advisories at [TelcoSec Substack](https://telcosec.substack.com/)
*   **YouTube Channel**: Watch lab walkthroughs and tutorials on [YouTube](https://www.youtube.com/@Telecom-Security)
*   **CTF Platform**: Test your cellular auditing skills on our [CTF Portal](https://ctf.telcosec.net/)
*   **Calculators & Tools**: Access online cellular protocol calculators at [calculators.telcosec.net](https://calculators.telcosec.net/) and tools at [tools.telcosec.net](https://tools.telcosec.net/)
*   **Official Updates**: Follow us on [LinkedIn](https://www.linkedin.com/company/telco-sec) and connect with the founder [Ruben Silva](https://www.linkedin.com/in/ruben-silva85/)
*   **Open-Source Projects**: Check out our code repositories at [GitHub (TelcoSec)](https://github.com/TelcoSec) and [GitHub (TelcoSec Labs)](https://github.com/TelcoSec-Labs)

---



### Wordlist Reference Table

| Category | File Path | Description | Audit Focus |
| :--- | :--- | :--- | :--- |
| Access Point Names | [apns/apn-global-common.txt](file:///m:/TelcoSec-Wordlists/apns/apn-global-common.txt) | List of generic and default APNs used globally. | Mobile data routing discovery |
| Access Point Names | [apns/apn-operators.txt](file:///m:/TelcoSec-Wordlists/apns/apn-operators.txt) | Operator-specific APN domain naming conventions. | Mobile carrier APN mapping |
| Access Point Names | [apns/apn-iot-m2m.txt](file:///m:/TelcoSec-Wordlists/apns/apn-iot-m2m.txt) | APNs dedicated to cellular IoT and industrial M2M devices. | Cellular IoT infrastructure auditing |
| Default Credentials | [credentials/core-network.txt](file:///m:/TelcoSec-Wordlists/credentials/core-network.txt) | Default credentials for 5G/4G core elements and network functions. | Core network access control checks |
| Default Credentials | [credentials/ran-elements.txt](file:///m:/TelcoSec-Wordlists/credentials/ran-elements.txt) | Base station and RAN controller default login combinations. | Radio Access Network auditing |
| Default Credentials | [credentials/voip-sip.txt](file:///m:/TelcoSec-Wordlists/credentials/voip-sip.txt) | Administrative logins for SIP Proxies, gateways, and PBXs. | VoIP infrastructure auditing |
| Default Credentials | [credentials/telco-hardware.csv](file:///m:/TelcoSec-Wordlists/credentials/telco-hardware.csv) | Structured default credentials database for vendor hardware. | Telecom hardware hardware audit |
| Default Credentials | [credentials/sim/sim-ota-test-keys.txt](file:///m:/TelcoSec-Wordlists/credentials/sim/sim-ota-test-keys.txt) | Default cryptokeys used in test SIM/eSIM cards and OTA servers. | SIM/eSIM OTA security testing |
| Protocol Brute-Force | [protocols/sip-extensions.txt](file:///m:/TelcoSec-Wordlists/protocols/sip-extensions.txt) | Common phone extension layouts for SIP scanning. | SIP extension brute-forcing |
| Protocol Brute-Force | [protocols/sip-usernames.txt](file:///m:/TelcoSec-Wordlists/protocols/sip-usernames.txt) | Standard SIP service and system usernames. | SIP account brute-forcing |
| Protocol Brute-Force | [protocols/sip/sip-passwords.txt](file:///m:/TelcoSec-Wordlists/protocols/sip/sip-passwords.txt) | Dictionary of common SIP/VoIP passwords extracted from defaults. | SIP password brute-forcing |
| Protocol Brute-Force | [protocols/sip/sip-headers.txt](file:///m:/TelcoSec-Wordlists/protocols/sip/sip-headers.txt) | Standard and custom SIP protocol headers. | SIP header parsing audits |
| Protocol Brute-Force | [protocols/sip/sip-methods.txt](file:///m:/TelcoSec-Wordlists/protocols/sip/sip-methods.txt) | Standard and custom SIP protocol request methods. | SIP method scanner audits |
| Protocol Brute-Force | [protocols/sip/sip-payloads.txt](file:///m:/TelcoSec-Wordlists/protocols/sip/sip-payloads.txt) | Input validation and injection payloads for SIP parsing. | SIP protocol injection audits |
| Protocol Brute-Force | [protocols/sip/sdp-attributes.txt](file:///m:/TelcoSec-Wordlists/protocols/sip/sdp-attributes.txt) | Session Description Protocol (SDP) attributes and fuzz inputs. | SDP body robustness checks |
| Protocol Brute-Force | [protocols/fuzz-generic.txt](file:///m:/TelcoSec-Wordlists/protocols/fuzz-generic.txt) | Generic fuzzing and boundary payloads (SQLi, command injection). | Generic parser boundary checks |
| Protocol Brute-Force | [protocols/ussd-shortcodes.txt](file:///m:/TelcoSec-Wordlists/protocols/ussd-shortcodes.txt) | Common carrier and device diagnostics shortcodes. | USSD diagnostic menu discovery |
| GTP Auditing | [protocols/gtp/gtp-ie-fuzzing.txt](file:///m:/TelcoSec-Wordlists/protocols/gtp/gtp-ie-fuzzing.txt) | Information Element fuzzing payloads for GTP-C packets. | PGW/GGSN parser robustness checks |
| GTP Auditing | [protocols/gtp/gtp-teid-bruteforce.txt](file:///m:/TelcoSec-Wordlists/protocols/gtp/gtp-teid-bruteforce.txt) | Sequential, boundary, and repeating hex values for TEIDs. | User plane hijacking audits |
| Signaling Auditing | [protocols/signaling/diameter-avps.txt](file:///m:/TelcoSec-Wordlists/protocols/signaling/diameter-avps.txt) | Commands, realms, and AVP lists for Diameter interface auditing. | Diameter edge/routing agent tests |
| Signaling Auditing | [protocols/signaling/diameter-avps-fuzzing.txt](file:///m:/TelcoSec-Wordlists/protocols/signaling/diameter-avps-fuzzing.txt) | AVP name-number mappings and boundary fuzz strings. | Diameter interface AVP fuzzing |
| Signaling Auditing | [protocols/signaling/ss7-global-titles.txt](file:///m:/TelcoSec-Wordlists/protocols/signaling/ss7-global-titles.txt) | Global Title formats and prefixes for routing audits. | SS7 MAP/CAP routing audits |
| Signaling Auditing | [protocols/signaling/ss7-point-codes.txt](file:///m:/TelcoSec-Wordlists/protocols/signaling/ss7-point-codes.txt) | Point codes in Zone-Area-Member and decimal formats. | SS7 network routing emulation |
| SMS Auditing | [protocols/sms/smpp-system-ids.txt](file:///m:/TelcoSec-Wordlists/protocols/sms/smpp-system-ids.txt) | Default system logins and system types for SMPP connections. | SMS gateway access control audits |
| SMS Auditing | [protocols/sms/sms-pdu-payloads.txt](file:///m:/TelcoSec-Wordlists/protocols/sms/sms-pdu-payloads.txt) | PDU payloads including Silent SMS, Flash SMS, and WAP Push. | SMS PDU processing checks |
| Roaming Identifiers | [plmns/mcc-mnc-list.txt](file:///m:/TelcoSec-Wordlists/plmns/mcc-mnc-list.txt) | Mobile Country Code and Network Code combinations. | PLMN ID validation and simulation |
| Roaming Identifiers | [plmns/imsi-prefixes.txt](file:///m:/TelcoSec-Wordlists/plmns/imsi-prefixes.txt) | Top operator IMSI prefixes for subscriber routing audits. | HSS lookup routing validation |
| 5G Core Auditing | [protocols/5g/sba-api-endpoints.txt](file:///m:/TelcoSec-Wordlists/protocols/5g/sba-api-endpoints.txt) | 5G Service-Based Architecture REST API paths. | Core NF endpoint discovery |
| 5G Core Auditing | [protocols/5g/network-slices.txt](file:///m:/TelcoSec-Wordlists/protocols/5g/network-slices.txt) | S-NSSAI identifiers (Slice Service Type and Slice Differentiator). | Slice boundary isolation audits |
| 5G Core Auditing | [protocols/5g/suci-routing-indicators.txt](file:///m:/TelcoSec-Wordlists/protocols/5g/suci-routing-indicators.txt) | Home Network Routing Indicator (HNRI) parameter combinations. | Subscriber routing and SEPP validation |
| 5G Core Auditing | [protocols/5g/nas-message-types.txt](file:///m:/TelcoSec-Wordlists/protocols/5g/nas-message-types.txt) | Hex codes for 5G Non-Access Stratum Mobility & Session Management. | Unauthenticated signaling checks |
| 5G Core Auditing | [protocols/5g/sba-fuzzing-payloads.txt](file:///m:/TelcoSec-Wordlists/protocols/5g/sba-fuzzing-payloads.txt) | JSON body injection and boundary payloads for 5G SBA NFs. | Core NF API fuzzing |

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

### 3. SS7 Point Code Generator
Generate, convert, and format ITU SS7 Point Codes (Decimal, Hex, Z-A-M).

**Usage:**
```bash
python scripts/ss7_point_code_generator.py --zam 2-034-1
python scripts/ss7_point_code_generator.py --generate --output point_codes.csv
```

### 4. OpenAPI Endpoint Extractor
Parse and extract REST API paths directly from 3GPP OpenAPI YAML specifications to maintain the API wordlists.

**Usage:**
```bash
python scripts/openapi_endpoint_extractor.py --spec TS29502_Nsmf_PDUSession.yaml --output endpoints.txt
```

---

## TelcoSec Projects

| Project / Platform | URL | Description |
| :--- | :--- | :--- |
| Main Website | [telcosec.net](https://www.telcosec.net/) | News, official research, and main company resources. |
| Blog | [blog.telcosec.net](https://blog.telcosec.net/) | In-depth mobile network vulnerability research and articles. |
| Academy | [app.telcosec.net](https://app.telcosec.net/) | Structured training courses and lab environments for signaling and 5G. |
| Community Hub | [community.telcosec.net](https://community.telcosec.net/) | Central access point for all community platforms and discussion channels. |
| Calculators | [calculators.telcosec.net](https://calculators.telcosec.net/) | Interactive tools for parsing and calculating cellular protocol structures. |
| Tools | [tools.telcosec.net](https://tools.telcosec.net/) | Protocol security analysis and network inspection tools. |
| CTF Portal | [ctf.telcosec.net](https://ctf.telcosec.net/) | Capture The Flag platform hosting mobile security challenges. |
| 3GPP Tracker | [3gpp.telcosec.net](https://3gpp.telcosec.net/) | Real-time monitoring of 3GPP standards, releases, and specifications. |
| Library | [library.telcosec.net](https://library.telcosec.net/) | A curated repository of whitepapers, standards, and research documents. |
| Portable BTS | [portable-bts.telcosec.net](https://portable-bts.telcosec.net/) | Lab installation guides and resources for portable base stations. |
| TelcoChisel OS | [github.com/TelcoSec/TelcoChiselOS](https://github.com/TelcoSec/TelcoChiselOS) | Custom Linux distribution purpose-built for telecom security researchers. |

---

## Contributing

We welcome contributions from the telecom security community! If you have payloads, default credentials, or scripts that would benefit researchers, please share them.

1. Review our [Contributing Guidelines](CONTRIBUTING.md) to understand the wordlist formats and standards.
2. Ensure you adhere to our [Code of Conduct](CODE_OF_CONDUCT.md).
3. If you find a security issue in the repository, please check our [Security Policy](SECURITY.md).

---

## Security Guidelines and Disclaimer
Ensure all assessments are conducted with explicit, written authorization from the target network operator. Improper use of these files (e.g., transmitting invalid GTP packets or executing unauthorized SS7 signaling) can cause service disruptions on live networks.