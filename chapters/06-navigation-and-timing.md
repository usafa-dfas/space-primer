# Chapter 6. Navigation and timing programs

## Overview

Positioning, navigation and timing (PNT) depends on a layered infrastructure: global navigation satellite systems (GNSS), regional constellations, correction and integrity services, user equipment and national time references. Four global systems—the U.S. Global Positioning System (GPS), the European Union’s Galileo, China’s BeiDou and Russia’s GLONASS—and the regional Quasi-Zenith Satellite System (QZSS) and Navigation with Indian Constellation (NavIC) programs form the core. GLONASS expands the Russian Globalnaya Navigatsionnaya Sputnikovaya Sistema, or Global Navigation Satellite System. The Korean Positioning System (KPS) is in development. Around them sit nine satellite-based augmentation system (SBAS) programs at differing stages, emerging low Earth orbit (LEO) services and lunar navigation demonstrations. The year's defining events:

- **GPS** finished the GPS III series (SV10, April) but cancelled the Next Generation Operational Control System (OCX) after about $6.3B, pushing full M-code and L5 operations onto an upgraded legacy ground system. GPS IIIF, the follow-on spacecraft generation, is targeted to fly from fiscal year 2027.
- **Galileo** ordered four more Second Generation satellites (16 total) and moved launches to Ariane 6; the first G2 pair is reported as more likely in 2027.
- **BeiDou** completed a fleet-wide in-orbit upgrade and launched its first next-generation test satellite, on the way to a LEO-MEO-high-orbit system by 2035.
- **Regional systems recovered**: NavIC returned to its four-satellite minimum with NVS-03, and QZSS added Michibiki 7 after losing Michibiki 5 to an H3 failure.
- **LEO PNT deployments advanced**: Xona launched its first six production Pulsar satellites, ESA's Celeste sent Europe's first LEO navigation signal, Iridium shipped its PNT chip, and the US Space Force cancelled its own Resilient GPS smallsats.
- **Interference** keeps rising: airline-reported spoofing nearly tripled between 2023 and 2025.

The survey covers six layers: global GNSS, regional systems, SBAS, LEO and alternative PNT, timing programs, and lunar navigation. The edition retains its December 1, 2026 evidence cutoff. Announced launch and service dates are targets; reported spacecraft counts retain the source’s counting basis and are not a common-date operational inventory.

[]{#applications-and-strategic-dependence}

## 6.1 Global GNSS constellations {#which-constellation-does-a-receiver-use}

All four global systems are operational, and each is in a generation handover: GPS to Block IIIF, Galileo to Second Generation (G2), BeiDou to its next-generation (BDS-4) test satellites, and GLONASS to K/K2 spacecraft.

| System | Operator | Fleet measure (different source dates and counting bases) | Current generation | Next generation and status |
| --- | --- | --- | --- | --- |
| GPS [@NAVSURV01] (US) | US Space Force | \~35 active across IIR, IIR-M, IIF and III | GPS III complete: SV10, the last of 10, launched 21 Apr 2026 | GPS IIIF (up to 22 sats, Lockheed Martin); first launch officially FY27, some reporting says as late as 2028 |
| Galileo [@NAVSURV02] (EU) | European Commission / EU Agency for the Space Programme (EUSPA), European Space Agency (ESA) as design authority | 34 launched through L14 (Dec 2025) | First generation; L15 (sats 35–36) listed for Q4 2026, then L16 | G2: 16 satellites ordered (6+6 in 2021, +4 in Oct 2026); first pair on Ariane 6 L17, second on L18 |
| BeiDou [@NAVSURV03] (China) | China Satellite Navigation Office | 50 operational (MEO, inclined geosynchronous orbit [IGSO], geostationary Earth orbit [GEO]) | BDS-3; fleet-wide in-orbit upgrade completed Jul 2026 | Next-gen test satellite launched 25 Jul 2026; full next-gen system targeted for 2035 with mixed LEO/MEO/high-orbit layers |
| GLONASS [@NAVSURV04] (Russia) | Roscosmos / Russian Ministry of Defence | \~24-satellite MEO constellation, mostly GLONASS-M | GLONASS-K1 replenishment launches (Aug and Sep 2026) | GLONASS-K2 (two launched: 2023, 2025); high-orbit GLONASS segment and small-sat renewal planned |

### GPS (United States)

The Global Positioning System (GPS) is operated by the U.S. Space Force. Its baseline constellation has 24 slots in six orbital planes near 20,200 km altitude, with additional spacecraft supporting continuity. The constellation provides civil signals without a subscription and restricted military capabilities through compatible equipment. Its significance is the installed base: transport, surveying, telecommunications, infrastructure timing and military platforms all depend on the service. [@GPSORB; @GPSAPP; @GPSMOD]

The GPS III series finished in 2026 on an accelerated cadence: SV09 launched 28 Jan 2026 and SV10 on 21 Apr 2026 [@NAVSURV01], the latter carrying an optical crosslink demonstration payload (Lockheed Martin [@NAVSURV05]). GPS IIIF adds a regional high-power military (M-code) signal, a laser retroreflector array and a search-and-rescue payload; the Director, Operational Test and Evaluation (DOT&E) reports the first IIIF launch is planned for FY27 with operational acceptance in FY28 [@NAVSURV06].

The biggest 2026 change is on the ground. The Space Force terminated the OCX next-generation control segment on 17 April 2026 [@NAVSURV07] after about $6.27 billion in program cost. Command and control instead moves to an upgraded legacy system through Architecture Evolution Plan Modernization (AEP-M), with about $199 million awarded to Lockheed Martin [@NAVSURV08] to support IIIF launch and operations. Full M-code and modernized civil signal (L2C, L5, L1C) operations had depended on OCX, so their timing is now tied to AEP-M.

Related efforts covered later: Navigation Technology Satellite-3 (NTS-3), Resilient GPS (R-GPS), and the Military GPS User Equipment (MGUE) receiver program, which the Government Accountability Office (GAO) continues to track [@NAVSURV09].

### Galileo (European Union)

Galileo gives the European Union an independently governed global navigation service. The European Commission owns the program, the EU Agency for the Space Programme manages services and ESA leads technical development. Its MEO architecture operates near 23,222 km. Open service, precise corrections, authentication, governmental service and search-and-rescue support are distinct offerings, with different receiver and access requirements. [@S47; @GALORB]

Galileo now launches on Ariane 6: L14 placed satellites 33 and 34 in orbit on 17 Dec 2025 [@NAVSURV10], leaving four first-generation satellites (L15, L16). G2 satellites add electric propulsion, inter-satellite links, a digitally reconfigurable payload and stronger authentication. ESA extended contracts in Oct 2026 [@NAVSURV02] with Thales Alenia Space and Airbus, bringing the G2 fleet to 16. Ground-compatibility tests with the first G2 flight hardware ran in July 2026 [@NAVSURV11]. Launch contracts cover L17 and L18 on Ariane 6 [@NAVSURV12]; the first G2 launch, originally targeted for 2026, now looks more likely in 2027.

Service upgrades in parallel: the Open Service Navigation Message Authentication (OSNMA) went operational in 2025, the High Accuracy Service (HAS) provides free precise point positioning (PPP) corrections with advertised decimeter-class accuracy under specified conditions, and the encrypted Public Regulated Service (PRS) serves governments.

### BeiDou (China)

The BeiDou Navigation Satellite System (BDS) combines MEO spacecraft near 21,500 km with geostationary and inclined geosynchronous components. China Satellite Navigation Office publishes the program’s service and development information. This mixed geometry connects global positioning with regional services and communications functions; it is not simply a Chinese copy of the GPS orbital layout. [@BDSORB; @GNSS]

BDS-3 has 50 operational satellites [@NAVSURV03] and finished a fleet-wide in-orbit upgrade by 1 Aug 2026. Published service levels are better than 10 m positioning, 0.2 m/s velocity and 20 ns timing, plus a PPP-B2b service at better than 0.3 m horizontal and 0.6 m vertical [@NAVSURV13]. BeiDou combines navigation with short-message communications, satellite-based augmentation (BDSBAS) and search-and-rescue support. These functions broaden its service portfolio; search-and-rescue support is also provided by other GNSS programs.

The next-generation system is under way: a next-generation test satellite launched on 25 Jul 2026 [@NAVSURV14] on a Long March 3B, and about three pilot satellites are planned around 2027 [@NAVSURV15]. The design target is a mixed high, medium and low Earth orbit constellation [@NAVSURV16] with meter-to-decimeter real-time accuracy, complete by 2035.

### GLONASS (Russia)

GLONASS abbreviates Globalnaya Navigatsionnaya Sputnikovaya Sistema, Russia’s Global Navigation Satellite System. It supplies an independently controlled civil and military service and is commonly combined with other GNSS in multi-constellation receivers. Its relatively high orbital inclination supports useful geometry at northern latitudes. [@GNSS]

Russia keeps the MEO constellation (19,100 km, 64.8° inclination) populated with GLONASS-K1 launches from Plesetsk, including one on 24 Aug 2026 [@NAVSURV17] and another on 17 Sep 2026 [@NAVSURV18]. Only two GLONASS-K2 satellites have flown, in Aug 2023 and Mar 2025 [@NAVSURV19]; sanctions on radiation-hardened electronics slowed the program. Russian presentations describe a small-satellite renewal that makes L1OC/L2OC open-signal families using code division multiple access (CDMA) fully operational by 2035 [@NAVSURV20], plus a planned high-orbit (inclined geosynchronous) GLONASS layer for better coverage over Russia.

## 6.2 Regional navigation systems {#regional-navigation-systems}

Three national regional systems operate or are in development; all use geostationary and inclined geosynchronous orbits to keep satellites high over one region. 2026 was a recovery year for two of them after launch failures.

| System | Country | Reported status at the edition cutoff | Orbits | Plan |
| --- | --- | --- | --- | --- |
| QZSS / Michibiki [@NAVSURV21] | Japan | QZS-7 launched 11 Aug 2026 on H3 F9; QZS-5 lost in the H3 F8 failure (Dec 2025) | Quasi-zenith (IGSO) + GEO | 7-satellite core for standalone positioning, growing toward 11 |
| NavIC / IRNSS [@NAVSURV22] | India | NVS-03 launched 30 Oct 2026 on GSLV-F18, restoring the 4-satellite minimum after a \~7-month outage | GEO + IGSO | NVS-04, NVS-05 and one more satellite to follow |
| KPS [@NAVSURV23] | South Korea | First-satellite critical design review done Oct 2026; now in manufacturing | 3 GEO + 5 IGSO | 8 satellites by 2035; first launch Sep 2029; 3.72 trillion South Korean won |

### QZSS (Japan)

The Quasi-Zenith Satellite System (QZSS), marketed as Michibiki, emphasizes visibility high over Japan, improving reception opportunities in terrain and built environments that obstruct low-elevation satellites. It combines inclined geosynchronous and geostationary geometry. [@QZSSORB]

QZSS complements GPS over Japan and the Asia-Oceania region, and broadcasts the Centimeter Level Augmentation Service (CLAS), Sub-meter Level Augmentation Service (SLAS), and signal authentication. Japan’s Multi-functional Satellite Augmentation System (MSAS) is a distinct aviation SBAS service whose broadcasts are supported through QZSS; SLAS is not another name for MSAS. Michibiki 7 reached orbit on 11 Aug 2026 [@NAVSURV24] after the H3 F8 failure delayed it from February. It also carries a US Space Force space-domain-awareness payload built by Massachusetts Institute of Technology (MIT) Lincoln Laboratory [@NAVSURV25]. With Michibiki 5 lost, the seven-satellite configuration that guarantees four satellites overhead at all times is only partly complete [@NAVSURV26] until a replacement flies.

### NavIC (India)

Navigation with Indian Constellation (NavIC), formerly the Indian Regional Navigation Satellite System (IRNSS), supplies regional navigation under the Indian Space Research Organisation (ISRO). Its service area centers on India and the surrounding region, with open and restricted services. [@NAVIC]

NavIC had fallen below operational strength after atomic-clock failures on first-generation IRNSS satellites and the NVS-02 failure in 2025 [@NAVSURV27], when its apogee motor valves did not open. NVS-03 launched on 30 Oct 2026 [@NAVSURV28] with the valves kept open as a precaution, and ISRO says it restores the minimum four-satellite configuration. NVS satellites carry indigenous rubidium clocks, add an L1 civil signal for interoperability with GPS, and support India's "One Nation, One Time" timing program. NVS-04 and NVS-05 are in advanced build [@NAVSURV29], with a fourth satellite planned after them.

### KPS (South Korea)

Korea's regional system will serve the peninsula and nearby Asia-Pacific with centimeter-class augmentation and GPS compatibility. The first launch slipped 20 months to Sep 2029 [@NAVSURV30] because of navigation payload design challenges. the Korea AeroSpace Administration (KASA) held the first satellite's critical design review on 20–22 Oct 2026 [@NAVSURV31], and ground antenna construction began at Geumsan in 2025. The program is supported by US and EU technical cooperation.

## 6.3 Satellite-based augmentation systems (SBAS) {#what-does-the-customer-buy}

SBAS broadcast GNSS corrections and integrity data from geostationary satellites, supporting suitably equipped aircraft flying approved Localizer Performance with Vertical guidance (LPV) approaches. Integrity—the timely warning that a signal should not be used—is as important as improved accuracy. Major modernization efforts pursue dual-frequency multi-constellation (DFMC) services, including GPS and Galileo combinations. Certification, geographic coverage and introduction schedules differ by provider; 2028 is a target for several programs rather than a universal service date.

| SBAS | Region | Status | Next step |
| --- | --- | --- | --- |
| Wide Area Augmentation System (WAAS) | United States, Canada, Mexico | Operational since 2003 | DFMC planned; tied to GPS L5 being declared operational |
| European Geostationary Navigation Overlay Service (EGNOS) [@NAVSURV32] | Europe | V2 certified for safety of life; V3 in development | V3 DFMC (GPS + Galileo L1/L5), message authentication, GEO-5; all 25 host-country site contracts signed by Sep 2026 [@NAVSURV33] |
| MSAS (via QZSS) | Japan | Operational; now broadcast from QZSS | DFMC via QZSS L5 |
| GPS Aided GEO Augmented Navigation (GAGAN) | India | Operational since 2015 (LPV 2022) | Extension to neighboring states; DFMC studies |
| System for Differential Corrections and Monitoring (SDCM) | Russia | Partial operations | Certification for aviation pending |
| BDSBAS | China | Broadcasting from BeiDou GEOs | International Civil Aviation Organization (ICAO) standards and certification work, DFMC |
| Korea Augmentation Satellite System (KASS) [@NAVSURV34] | South Korea | Operational since 2023 on MEASAT-3d | Second GEO; DFMC |
| Southern Positioning Augmentation Network (SouthPAN) [@NAVSURV35] | Australia, New Zealand | Early open services (L1, DFMC, PPP) since Sep 2022 | Safety-of-life L1 SBAS certification in 2028; Inmarsat I-8 GEO hosts |
| African satellite-based augmentation / Augmented Navigation for Africa (A-SBAS / ANGA) | Africa and Indian Ocean (ASECNA) | Test-bed and early open service | Operational safety-of-life service later this decade |

SouthPAN is the first SBAS in the Southern Hemisphere and the first to field DFMC and PPP open services; Lockheed Martin and GMV completed its critical design review [@NAVSURV36], and the Inmarsat I-8 satellites carrying its payload are scheduled for 2026 launches [@NAVSURV37]. EGNOS V3 adds a new message type, built-in security and coverage extension toward Iceland and the southern and eastern neighborhoods, with DFMC service expected around 2028 [@NAVSURV38].

## 6.4 LEO and alternative PNT {#leo-and-alternative-pnt}

Low Earth orbit PNT moved from demonstration to early service in 2026. Satellites at roughly 500–1,200 km have shorter propagation paths than medium Earth orbit (MEO) GNSS, and their geometry changes rapidly. These properties can support stronger received signals and faster precise-positioning convergence, but performance depends on transmitted power, waveform, receiver, geometry and service design. LEO alone does not make a service immune to interference. Commercial firms lead in the US; governments lead in Europe and China.

| Program | Owner | Approach | Reported status at the edition cutoff |
| --- | --- | --- | --- |
| Iridium PNT [@NAVSURV39] | Iridium (US) | PNT signal from the 66-satellite crosslinked Iridium constellation (formerly Satelles STL) | Operational; PNT application-specific integrated circuit (ASIC) commercially available since 14 Jul 2026 [@NAVSURV40] |
| Pulsar [@NAVSURV41] | Xona Space Systems (US) | Dedicated L-band LEO GNSS, \~258 satellites at \~1,080 km, authenticated signals | First six production satellites launched Oct 2026 on SpaceX Bandwagon; beta service early 2027; FCC full-constellation authorization Aug 2026 [@NAVSURV42] |
| TrustPoint [@NAVSURV43] | TrustPoint (US) | Encrypted C-band LEO GNSS | Three demo satellites in orbit; ground-to-space demonstration Jan 2026; first C-band GNSS antenna with Calian, Oct 2026 [@NAVSURV44] |
| Celeste (LEO-PNT) [@NAVSURV45] | ESA | 11-satellite in-orbit demonstration testing L, S, C and UHF bands | IOD-1 (GMV) and IOD-2 (Thales Alenia Space) launched 28 Mar 2026 on Electron; first signal 8 Apr 2026; in-orbit preparatory phase funded at ESA’s 2025 ministerial council |
| CentiSpace [@NAVSURV46] | Beijing Future Navigation (China) | LEO GNSS augmentation, planned 160–190 satellites | Multiple 2026 batches (Jielong-3, Kuaizhou-11) |
| Geely Future Mobility Constellation [@NAVSURV47] | Geespace (China) | Combined comms, navigation augmentation and remote sensing for vehicles | First-phase constellation complete; \~10 cm augmented accuracy claimed |
| BeiDou LEO layer | CSNO (China) | LEO satellites inside next-gen BeiDou | Part of the 2035 next-generation architecture |
| NTS-3 [@NAVSURV48] | AFRL / USSF, built by L3Harris | Fully reprogrammable PNT satellite in GEO | Launched Aug 2025 on Vulcan; one year of experiments (high-power signals, new message formats, on-orbit software updates) |
| Resilient GPS (R-GPS) [@NAVSURV49] | US Space Force | Proliferated small GPS-signal satellites | Terminated 19 Jan 2026; Congress has pushed to restore funding |

### Notes on the main efforts

- **US government.** With R-GPS cancelled, the Space Force is leaning on commercial LEO providers through SpaceWERX and other AltPNT contracts, plus the NTS-3 results for GPS IIIF and later "Gen 4" design. Congressional appropriators objected to both the R-GPS cut and the pause in GPS IIIF procurement [@NAVSURV50].
- **Europe.** Celeste is the testbed for a possible operational EU LEO layer alongside Galileo; it is part of ESA's European Resilience from Space initiative.
- **China.** China is building LEO augmentation commercially (CentiSpace, Geespace) and as part of BeiDou's next generation, adding commercial augmentation to the state-led navigation architecture.
- **Signals of opportunity.** Researchers also navigate using signals from communications megaconstellations (Starlink, OneWeb, Guowang) without operator cooperation; research demonstrations should be distinguished from an operator-supported navigation service with a performance commitment.

## 6.5 Space timing and clock programs {#space-timing-and-clock-programs}

GNSS are fundamentally timing systems. Navigation satellites use atomic frequency standards, including rubidium, cesium and passive hydrogen masers, while ground control maintains the constellation’s system time and broadcasts corrections. Each system has defined relationships to realizations of Coordinated Universal Time (UTC); system time is not simply identical to UTC. Electricity networks, telecommunications and financial infrastructure make extensive use of satellite-derived time. Dedicated space-timing work in 2026 centers on three things: flying better clocks, moving to optical time transfer, and protecting national time sources.

| Program | Lead | What it does | Reported status at the edition cutoff |
| --- | --- | --- | --- |
| Atomic Clock Ensemble in Space (ACES) [@NAVSURV51] | ESA, France’s Centre National d’Études Spatiales (CNES), Airbus | Laser-cooled cesium clock (PHARAO) + space hydrogen maser on the ISS, compared with ground clocks via microwave and optical links; target 1×10⁻¹⁶ | Launched 21 Apr 2025; CNES completed PHARAO in-flight acceptance at the end of Jun 2026 [@NAVSURV52] |
| OpSTAR [@NAVSURV53] | ESA | Optical synchronised time and ranging demonstrator: laser links to distribute time and ranging between satellites and ground | Approved at ESA’s 2025 ministerial council; in definition |
| TEMPO.Space / KAIROS [@NAVSURV54] | QuantX Labs (Australia) | Rubidium optical atomic clock for space | Optical frequency comb flew in Mar 2026; full clock planned for late 2026 |
| GOACE [@NAVSURV55] | ESA Navigation Innovation and Support Programme (NAVISP), Rolex Quantum, Swiss research organization CSEM | Compact rubidium optical clock for evaluation | 27-month project started Feb 2026 |
| GNSS clock upgrades | Galileo G2, GPS IIIF, BeiDou next-gen, NavIC NVS | Improved masers, indigenous rubidium clocks, inter-satellite ranging and time transfer | In production; see GNSS sections |
| Coordinated Lunar Time (LTC) [@NAVSURV56] | NASA with international partners | Time standard for the Moon | Definition under way after a 2024 White House directive |

Several GNSS operators also treat timing as its own service. China quotes BeiDou timing accuracy within 20 ns; India ties NavIC to its "One Nation, One Time" program; Iridium markets its LEO signal for timing indoors and under jamming. The next step in space clocks is optical: optical atomic clocks and laser time transfer, as in OpSTAR, could improve timing and ranging architectures. Reprogrammable signal experiments such as NTS-3 address a different part of navigation modernization; they should not be treated as demonstrations of optical-clock performance.

## 6.6 Lunar and cislunar navigation {#lunar-and-cislunar-navigation}

Lunar PNT is moving from "use Earth GNSS at the Moon" experiments to dedicated relay-and-navigation satellites. The supplied program reports place initial dedicated services in the 2027–2028 period, subject to development and launch schedules. The United States, Europe and Japan are developing interoperability through LunaNet. China is building a separate Queqiao network.

| Program | Lead | Role | Reported status at the edition cutoff |
| --- | --- | --- | --- |
| LunaNet [@NAVSURV57] | NASA, ESA, JAXA | LunaNet Interoperability Specification (LNIS) for lunar comms and PNT, including the Augmented Forward Signal (AFS) | Spec published; joint Lunar Augmented Navigation Service (LANS) demo targeted for 2028–29 [@NAVSURV58] |
| LCRNS / Near Space Network lunar relay [@NAVSURV59] | NASA, Intuitive Machines (up to $4.82B, 5 satellites) | Commercial lunar relay with onboard PNT | Altus-1 first relay carries NASA's NavCube3-mini GNSS receiver (delivered Jul 2026); first launch now projected for early 2027 [@NAVSURV60], two more on IM-4 |
| Moonlight [@NAVSURV61] | ESA, Telespazio-led consortium | Dedicated lunar comms + navigation constellation | Initial operations end 2028, full operations 2030 |
| Lunar Pathfinder [@NAVSURV62] | ESA, SSTL | Comms relay with GNSS weak-signal receiver experiment | Launch now planned 2027 on Firefly's Blue Ghost 2 (NASA CLPS) |
| NovaMoon [@NAVSURV62] | ESA | Lunar surface reference station to generate corrections for Moonlight and other services | Introduced Oct 2026 |
| Lunar Navigation Satellite System (LNSS) | JAXA | Japanese lunar navigation satellite system | Concept, LunaNet-compatible |
| Queqiao constellation [@NAVSURV63] | CNSA / Deep Space Exploration Lab | Lunar comms + navigation for Chang'e and the ILRS | Queqiao-2 plus Tiandu-1/2 test satellites in orbit since 2024; basic constellation around 2040 [@NAVSURV64] |

Earth GNSS signals have been acquired and used in navigation demonstrations at lunar distance; this does not establish continuous lunar coverage or a guaranteed service. NASA and the Italian Space Agency's Lunar GNSS Receiver Experiment (LuGRE), on Firefly's Blue Ghost 1, tracked GPS and Galileo for more than 111 hours in 2025 [@NAVSURV65], the first real-time GNSS fixes on the Moon. NASA's plan is phased: GNSS for transit and early operations, then GNSS plus lunar PNT services, then broad use of LunaNet services. All of it depends on a common lunar reference frame and Coordinated Lunar Time (LTC), which NASA is defining with partners.

## 6.7 Cross-cutting trends, threats and what to watch {#what-has-been-modernized}

Interference is now the main force shaping PNT programs. The International Air Transport Association (IATA) reported a 67% rise in GNSS jamming and a 193% rise in spoofing incidents in 2025 versus 2023 [@NAVSURV66], concentrated around the Baltic, Black Sea, Eastern Mediterranean and Middle East. In Lithuania, spoofing cases reportedly jumped from several hundred to more than 3,000 per month [@NAVSURV67] after jamming infrastructure expanded in Kaliningrad.

### Trends

- **Authentication everywhere.** Galileo OSNMA is live, QZSS and BeiDou authenticate, Xona and Iridium build authentication in, and EGNOS V3 adds SBAS message authentication.
- **Multi-orbit architectures.** BeiDou's next generation, the NTS-3 GEO experiment, LEO layers (Xona, TrustPoint, Celeste, CentiSpace) and SBAS GEOs all point to PNT spread across LEO, MEO and GEO rather than a single MEO layer.
- **Dual-frequency, multi-constellation by default.** Dual-frequency, multi-constellation reception is increasingly available in phones and professional receivers, although support varies by device; SBAS DFMC services arrive around 2028.
- **Reprogrammable payloads.** Galileo G2, NTS-3 and GPS IIIF can change signals and messages on orbit to answer new threats.
- **Commercial providers alongside governments.** The US has shifted resilience work toward commercial LEO (after cancelling R-GPS); Europe and China keep it mostly government-led.
- **Ground segments as the bottleneck.** OCX's cancellation shows the control segment can hold back new signals (full M-code, L5 operations) for years after the satellites fly.
- **Sovereign systems keep multiplying.** India restored NavIC, Japan is completing QZSS, Korea's KPS is in manufacture, and SBAS programs now extend to Australia and New Zealand, Korea and Africa, with different open-service and aviation-certification status.

### What to watch, 2027–2030

1. Early 2027: Xona Pulsar beta service; Intuitive Machines' first lunar relay (Altus-1).
2. 2027: first Galileo G2 launch (L17); BeiDou next-gen pilot satellites; ESA Lunar Pathfinder.
3. FY27–2028: first GPS IIIF launch, and AEP-M readiness to fly it.
4. 2028: SouthPAN safety-of-life and EGNOS V3 dual-frequency multi-constellation milestones; Moonlight initial operations.
5. 2028–29: LunaNet LANS interoperability demonstration.
6. Sep 2029: first KPS satellite.
7. 2030–2035: Moonlight full operations (2030); KPS and next-gen BeiDou complete (2035); Xona full constellation deadline (2035).

## Summary

Global GNSS supplies the shared position and time references on which regional augmentation, professional surveying, transport and military equipment depend. Regional constellations provide sovereign service and favorable local geometry; SBAS adds corrections and integrity for approved users. Commercial LEO offerings and government experiments seek stronger signals, faster convergence and additional resilience, while clocks and time-transfer programs improve the underlying reference infrastructure. Lunar navigation extends the same need for interoperable signals, reference frames and time to a new operating region.

The important transitions are therefore system-wide: spacecraft, ground control, receiver deployment, certification and access to corrections all determine what users can actually obtain. Authentication, independent sensing and clocks, interference monitoring and diversified architectures address different failure modes. A comprehensive PNT portfolio combines these measures instead of treating one new constellation as a complete substitute for the others.
