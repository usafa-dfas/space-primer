# Space-Based Navigation and Timing Programs: A Global Survey

Dec 2, 2026 · @Wyatt Harris

## Summary

As of December 2026, four global GNSS (GPS, Galileo, BeiDou, GLONASS) and two operating regional systems (QZSS, NavIC) underpin world PNT, with Korea's KPS in development. Around them sit nine SBAS, a fast-growing LEO layer, and the first lunar navigation services. The year's defining events:

- **GPS** finished the GPS III series (SV10, April) but cancelled the OCX ground system after about $6.3B, pushing full M-code and L5 operations onto an upgraded legacy ground system. GPS IIIF is due to fly from FY27.
- **Galileo** ordered four more Second Generation satellites (16 total) and moved launches to Ariane 6; the first G2 pair now looks like 2027.
- **BeiDou** completed a fleet-wide in-orbit upgrade and launched its first next-generation test satellite, on the way to a LEO-MEO-high-orbit system by 2035.
- **Regional systems recovered**: NavIC returned to its four-satellite minimum with NVS-03, and QZSS added Michibiki 7 after losing Michibiki 5 to an H3 failure.
- **LEO PNT went live**: Xona launched its first six production Pulsar satellites, ESA's Celeste sent Europe's first LEO navigation signal, Iridium shipped its PNT chip, and the US Space Force cancelled its own Resilient GPS smallsats.
- **Interference** keeps rising: airline-reported spoofing nearly tripled between 2023 and 2025.

The survey covers six layers: global GNSS, regional systems, SBAS, LEO and alternative PNT, timing programs, and lunar navigation. Dates and statuses are from public sources current to the date above; launch dates in this field slip often.

## Global GNSS constellations

All four global systems are operational, and each is in a generation handover: GPS to Block IIIF, Galileo to Second Generation (G2), BeiDou to its next-generation (BDS-4) test satellites, and GLONASS to K/K2 spacecraft.

| System | Operator | In-orbit fleet (latest public figure) | Current generation | Next generation and status |
| --- | --- | --- | --- | --- |
| [GPS](https://www.airandspaceforces.com/weapons/gps/) (US) | US Space Force | \~35 active across IIR, IIR-M, IIF and III | GPS III complete: SV10, the last of 10, launched 21 Apr 2026 | GPS IIIF (up to 22 sats, Lockheed Martin); first launch officially FY27, some reporting says as late as 2028 |
| [Galileo](https://www.esa.int/Applications/Satellite_navigation/Galileo/ESA_procures_four_new_Galileo_Second_Generation_satellites) (EU) | European Commission / EUSPA, ESA as design authority | 34 launched through L14 (Dec 2025) | First generation; L15 (sats 35–36) listed for Q4 2026, then L16 | G2: 16 satellites ordered (6+6 in 2021, +4 in Oct 2026); first pair on Ariane 6 L17, second on L18 |
| [BeiDou](https://news.cgtn.com/news/2026-08-01/China-s-BeiDou-Navigation-Satellite-System-completes-in-orbit-upgrade-1PfkEk924Kc/p.html) (China) | China Satellite Navigation Office | 50 operational (MEO, IGSO, GEO) | BDS-3; fleet-wide in-orbit upgrade completed Jul 2026 | Next-gen test satellite launched 25 Jul 2026; full next-gen system targeted for 2035 with mixed LEO/MEO/high-orbit layers |
| [GLONASS](https://en.wikipedia.org/wiki/GLONASS-K) (Russia) | Roscosmos / Russian MoD | \~24-satellite MEO constellation, mostly GLONASS-M | GLONASS-K1 replenishment launches (Aug and Sep 2026) | GLONASS-K2 (two launched: 2023, 2025); high-orbit GLONASS segment and small-sat renewal planned |

### GPS (United States)

The GPS III series finished in 2026 on an accelerated cadence: [SV09 launched 28 Jan 2026 and SV10 on 21 Apr 2026](https://www.airandspaceforces.com/weapons/gps/), the latter carrying an optical crosslink demonstration payload ([Lockheed Martin](https://investors.lockheedmartin.com/node/52761/pdf)). GPS IIIF adds a regional high-power military (M-code) signal, a laser retroreflector array and a search-and-rescue payload; DOT&E says the [first IIIF launch is planned for FY27 with operational acceptance in FY28](https://www.dote.osd.mil/Portals/97/pub/reports/FY2025/af/2025gps.pdf).

The biggest 2026 change is on the ground. The Space Force [terminated the OCX next-generation control segment on 17 April 2026](https://www.spaceforce.mil/News/Article-Display/Article/4465024/ussf-terminates-program-for-the-global-positioning-system-next-generation-opera/) after about $6.27 billion in program cost. Command and control instead moves to an upgraded legacy system, [AEP-M, with about $199 million awarded to Lockheed Martin](https://www.airandspaceforces.com/space-force-new-gps-ground-architecture-plan/) to support IIIF launch and operations. Full M-code and modernized civil signal (L2C, L5, L1C) operations had depended on OCX, so their timing is now tied to AEP-M.

Related efforts covered later: Navigation Technology Satellite-3 (NTS-3), Resilient GPS (R-GPS), and the Military GPS User Equipment (MGUE) receiver program, which [GAO continues to track](https://files.gao.gov/reports/GAO-27-107676/index.html).

### Galileo (European Union)

Galileo now launches on Ariane 6: [L14 placed satellites 33 and 34 in orbit on 17 Dec 2025](https://www.euspa.europa.eu/eu-space-programme/galileo/galileo-launch-14), leaving four first-generation satellites (L15, L16). G2 satellites add electric propulsion, inter-satellite links, a digitally reconfigurable payload and stronger authentication. ESA [extended contracts in Oct 2026](https://www.esa.int/Applications/Satellite_navigation/Galileo/ESA_procures_four_new_Galileo_Second_Generation_satellites) with Thales Alenia Space and Airbus, bringing the G2 fleet to 16. Ground-compatibility tests with the first G2 flight hardware ran in [July 2026](https://www.esa.int/Applications/Satellite_navigation/Ground_Control_to_Galileo_Second_Generation). Launch contracts cover [L17 and L18 on Ariane 6](https://www.arianespace.com/?p=1358); the first G2 launch, originally targeted for 2026, now looks more likely in 2027.

Service upgrades in parallel: the Open Service Navigation Message Authentication (OSNMA) went operational in 2025, the High Accuracy Service (HAS) provides free \~20 cm PPP corrections, and the encrypted Public Regulated Service (PRS) serves governments.

### BeiDou (China)

BDS-3 has [50 operational satellites](https://news.cgtn.com/news/2026-08-01/China-s-BeiDou-Navigation-Satellite-System-completes-in-orbit-upgrade-1PfkEk924Kc/p.html) and finished a fleet-wide in-orbit upgrade by 1 Aug 2026. Published service levels are better than 10 m positioning, 0.2 m/s velocity and 20 ns timing, plus a PPP-B2b service at [better than 0.3 m horizontal and 0.6 m vertical](https://english.spacechina.com/n17212/c4567024/content.html). BeiDou also uniquely offers short-message communication, satellite-based augmentation (BDSBAS) and an international search-and-rescue payload.

The next-generation system is under way: a [next-generation test satellite launched on 25 Jul 2026](https://cislunarspace.cn/en/space-news/2026/07/2026-07-25-next-gen-beidou-test-satellite-launch/) on a Long March 3B, and [about three pilot satellites are planned around 2027](https://cntechpost.com/2026/03/13/china-to-upgrade-beidou-satellite-network-boost-navigation-services). The design target is a [mixed high, medium and low Earth orbit constellation](https://satnews.com/2024/12/02/china-set-to-build-next-generation-beidou-system/) with meter-to-decimeter real-time accuracy, complete by 2035.

### GLONASS (Russia)

Russia keeps the MEO constellation (19,100 km, 64.8° inclination) populated with GLONASS-K1 launches from Plesetsk, including one on [24 Aug 2026](https://www.rocketlaunch.live/launch/kosmos-glonass-k1-no) and another on [17 Sep 2026](https://keeptrack.space/launch/2026-216). Only two GLONASS-K2 satellites have flown, in [Aug 2023 and Mar 2025](https://space.skyrocket.de/doc%5Fsdat/uragan-k2.htm); sanctions on radiation-hardened electronics slowed the program. Russian presentations describe a [small-satellite renewal that makes L1OC/L2OC CDMA open signals fully operational by 2035](https://home.csis.u-tokyo.ac.jp/~dinesh/GNSS_Train_files/202501/PresentationMaterials/02_GLONASS.pdf), plus a planned high-orbit (inclined geosynchronous) GLONASS layer for better coverage over Russia.

## Regional navigation systems

Three national regional systems operate or are in development; all use geostationary and inclined geosynchronous orbits to keep satellites high over one region. 2026 was a recovery year for two of them after launch failures.

| System | Country | Status (Dec 2026) | Orbits | Plan |
| --- | --- | --- | --- | --- |
| [QZSS / Michibiki](https://global.jaxa.jp/press/2026/08/20260811-1_e.html) | Japan | QZS-7 launched 11 Aug 2026 on H3 F9; QZS-5 lost in the H3 F8 failure (Dec 2025) | Quasi-zenith (IGSO) + GEO | 7-satellite core for standalone positioning, growing toward 11 |
| [NavIC / IRNSS](https://www.siasat.com/isros-gslv-places-nvs-03-satellite-in-orbit-modi-congratulates-3567508/amp/) | India | NVS-03 launched 30 Oct 2026 on GSLV-F18, restoring the 4-satellite minimum after a \~7-month outage | GEO + IGSO | NVS-04, NVS-05 and one more satellite to follow |
| [KPS](https://www.korea.net/NewsFocus/Sci-Tech/view?articleId=303352) | South Korea | First-satellite critical design review done Oct 2026; now in manufacturing | 3 GEO + 5 IGSO | 8 satellites by 2035; first launch Sep 2029; KRW 3.72 trillion |

### QZSS (Japan)

QZSS complements GPS over Japan and the Asia-Oceania region, and also broadcasts centimeter-level augmentation (CLAS), sub-meter augmentation (SLAS, which also serves as Japan's MSAS SBAS), and a signal authentication service. Michibiki 7 reached orbit on [11 Aug 2026](https://space.com/space-exploration/launches-spacecraft/japan-h3-rocket-launch-navigation-satellite-michibiki-7) after the H3 F8 failure delayed it from February. It also carries a [US Space Force space-domain-awareness payload built by MIT Lincoln Laboratory](https://www.ll.mit.edu/news/us-space-force-and-japan-successfully-launch-us-sovereign-space-domain-awareness-payload). With Michibiki 5 lost, the seven-satellite configuration that guarantees four satellites overhead at all times is [only partly complete](https://theregister.com/science/2026/08/11/japan-kind-of-completes-its-sovereign-satnav-constellation/5285838) until a replacement flies.

### NavIC (India)

NavIC had fallen below operational strength after atomic-clock failures on first-generation IRNSS satellites and the [NVS-02 failure in 2025](https://theprint.in/india/navigation-satellite-nvs-03-ready-for-launch-jitendra-singh/3006373/), when its apogee motor valves did not open. [NVS-03 launched on 30 Oct 2026](https://www.chronicleindia.in/current-affairs/18465-isro-launches-nvs-03-navigation-satellite) with the valves kept open as a precaution, and ISRO says it restores the minimum four-satellite configuration. NVS satellites carry indigenous rubidium clocks, add an L1 civil signal for interoperability with GPS, and support India's "One Nation, One Time" timing program. [NVS-04 and NVS-05 are in advanced build](https://www.business-standard.com/india-news/india-isro-navic-nvs-03-launch-three-more-satellites-leo-collision-risk-gaganyaan-bas-126080600396_1.html), with a fourth satellite planned after them.

### KPS (South Korea)

Korea's regional system will serve the peninsula and nearby Asia-Pacific with centimeter-class augmentation and GPS compatibility. The first launch [slipped 20 months to Sep 2029](https://www.asiae.co.kr/en/article/2025051510145926719) because of navigation payload design challenges. KASA held the [first satellite's critical design review on 20–22 Oct 2026](https://www.seoulz.com/news/kasa-completes-critical-design-review-first-kps-navigation-satellite), and ground antenna construction began at Geumsan in 2025. The program is supported by US and EU technical cooperation.

## Satellite-based augmentation systems (SBAS)

SBAS broadcast GNSS corrections and integrity data from geostationary satellites, letting aircraft fly GPS-guided approaches to LPV minima. Every major SBAS is now moving to dual-frequency multi-constellation (DFMC) service on L1/L5, augmenting Galileo as well as GPS; most target operations around 2028.

| SBAS | Region | Status | Next step |
| --- | --- | --- | --- |
| WAAS | United States, Canada, Mexico | Operational since 2003 | DFMC planned; tied to GPS L5 being declared operational |
| [EGNOS](https://www.euspa.europa.eu/sites/default/files/documents/02_EGNOS.pdf) | Europe | V2 certified for safety of life; V3 in development | V3 DFMC (GPS + Galileo L1/L5), message authentication, GEO-5; [all 25 host-country site contracts signed by Sep 2026](https://pre-egnos.gsc-europa.eu/node/11947) |
| MSAS (via QZSS) | Japan | Operational; now broadcast from QZSS | DFMC via QZSS L5 |
| GAGAN | India | Operational since 2015 (LPV 2022) | Extension to neighboring states; DFMC studies |
| SDCM | Russia | Partial operations | Certification for aviation pending |
| BDSBAS | China | Broadcasting from BeiDou GEOs | ICAO certification work, DFMC |
| [KASS](https://www.koreatimes.co.kr/www/tech/2022/06/133_331505.html) | South Korea | Operational since 2023 on MEASAT-3d | Second GEO; DFMC |
| [SouthPAN](https://www.ga.gov.au/sbas) | Australia, New Zealand | Early open services (L1, DFMC, PPP) since Sep 2022 | Safety-of-life L1 SBAS certification in 2028; Inmarsat I-8 GEO hosts |
| A-SBAS / ANGA | Africa and Indian Ocean (ASECNA) | Test-bed and early open service | Operational safety-of-life service later this decade |

SouthPAN is the first SBAS in the Southern Hemisphere and the first to field DFMC and PPP open services; [Lockheed Martin and GMV completed its critical design review](https://australianaviation.com.au/2025/07/southpan-passes-final-review-before-testing/), and the Inmarsat I-8 satellites carrying its payload are [scheduled for 2026 launches](https://insidegnss.com/?p=191365). EGNOS V3 adds a new message type, built-in security and coverage extension toward Iceland and the southern and eastern neighborhoods, with [DFMC service expected around 2028](https://insidegnss.com/?p=188705).

## LEO and alternative PNT

Low Earth orbit PNT moved from demonstration to early service in 2026. Satellites at 500–1,200 km deliver signals tens to a thousand times stronger than MEO GNSS and change geometry fast, which helps against jamming and speeds precise-positioning convergence. Commercial firms lead in the US; governments lead in Europe and China.

| Program | Owner | Approach | Status (Dec 2026) |
| --- | --- | --- | --- |
| [Iridium PNT](https://www.iridium.com/iridium-pnt) | Iridium (US) | PNT signal from the 66-satellite crosslinked Iridium constellation (formerly Satelles STL) | Operational; [PNT ASIC chip commercially available since 14 Jul 2026](https://www.barchart.com/story/news/3269707/iridium-announces-commercial-availability-of-iridium-pnt-asic-bringing-resilient-gnss-protection-to-devices-worldwide) |
| [Pulsar](https://www.satellitetoday.com/technology/2026/10/23/xona-prepares-to-start-navigation-service-in-beta-with-recent-launch-and-250m-raise/) | Xona Space Systems (US) | Dedicated L-band LEO GNSS, \~258 satellites at \~1,080 km, authenticated signals | First six production satellites launched Oct 2026 on SpaceX Bandwagon; beta service early 2027; [FCC full-constellation authorization Aug 2026](https://www.xonaspace.com/news/fcc-authorization) |
| [TrustPoint](https://www.gpsworld.com/?p=113893) | TrustPoint (US) | Encrypted C-band LEO GNSS | Three demo satellites in orbit; LEONS ground-to-space demo Jan 2026; [first C-band GNSS antenna with Calian, Oct 2026](https://satnews.com/2026/10/14/trustpoint-and-calian-deliver-industrys-first-mass-market-ready-c-band-gnss-antenna/) |
| [Celeste (LEO-PNT)](https://www.esa.int/Applications/Navigation/ESA_s_Celeste_broadcasts_first_navigation_signal_from_low_Earth_orbit) | ESA | 11-satellite in-orbit demonstration testing L, S, C and UHF bands | IOD-1 (GMV) and IOD-2 (Thales Alenia Space) launched 28 Mar 2026 on Electron; first signal 8 Apr 2026; in-orbit preparatory phase funded at CM25 |
| [CentiSpace](https://keeptrack.space/launch/2026-060) | Beijing Future Navigation (China) | LEO GNSS augmentation, planned 160–190 satellites | Multiple 2026 batches (Jielong-3, Kuaizhou-11) |
| [Geely Future Mobility Constellation](https://kr-asia.com/chinas-answer-to-starlink-geespace-completes-first-satellite-constellation) | Geespace (China) | Combined comms, navigation augmentation and remote sensing for vehicles | First-phase constellation complete; \~10 cm augmented accuracy claimed |
| BeiDou LEO layer | CSNO (China) | LEO satellites inside next-gen BeiDou | Part of the 2035 next-generation architecture |
| [NTS-3](https://www.l3harris.com/newsroom/editorial/2026/09/one-year-nts-3-delivering-future-resilient-pnt) | AFRL / USSF, built by L3Harris | Fully reprogrammable PNT satellite in GEO | Launched Aug 2025 on Vulcan; one year of experiments (high-power signals, new message formats, on-orbit software updates) |
| [Resilient GPS (R-GPS)](https://satnews.com/2026/02/05/space-force-may-be-done-with-r-gps-but-congress-isnt/) | US Space Force | Proliferated small GPS-signal satellites | Terminated 19 Jan 2026; Congress has pushed to restore funding |

### Notes on the main efforts

- **US government.** With R-GPS cancelled, the Space Force is leaning on commercial LEO providers through SpaceWERX and other AltPNT contracts, plus the NTS-3 results for GPS IIIF and later "Gen 4" design. Congressional appropriators objected to both the R-GPS cut and the [pause in GPS IIIF procurement](https://breakingdefense.com/2026/01/as-space-force-wraps-up-gps-iii-launches-worried-lawmakers-push-for-more-anti-jam-capability/).
- **Europe.** Celeste is the testbed for a possible operational EU LEO layer alongside Galileo; it is part of ESA's European Resilience from Space initiative.
- **China.** China is building LEO augmentation commercially (CentiSpace, Geespace) and as part of BeiDou's next generation, giving it the most layered PNT plan of any state.
- **Signals of opportunity.** Researchers also navigate using signals from communications megaconstellations (Starlink, OneWeb, Guowang) without operator cooperation; no operator offers this as a service today.

## Space timing and clock programs

GNSS are first of all timing systems: every navigation satellite flies rubidium, cesium or hydrogen-maser clocks steered to national UTC realizations, and most power grids, telecom networks and financial markets take their time from GPS. Dedicated space-timing work in 2026 centers on three things: flying better clocks, moving to optical time transfer, and protecting national time sources.

| Program | Lead | What it does | Status (Dec 2026) |
| --- | --- | --- | --- |
| [ACES](https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/ACES_finds_its_home_in_orbit) | ESA, CNES, Airbus | Laser-cooled cesium clock (PHARAO) + space hydrogen maser on the ISS, compared with ground clocks via microwave and optical links; target 1×10⁻¹⁶ | Launched 21 Apr 2025; [CNES completed PHARAO in-flight acceptance at the end of Jun 2026](https://cnes.fr/en/node/2957) |
| [OpSTAR](https://www.esa.int/ga/articles/introducing-opstar) | ESA | Optical synchronised time and ranging demonstrator: laser links to distribute time and ranging between satellites and ground | Approved at CM25; in definition |
| [TEMPO.Space / KAIROS](https://www.janes.com/defence-intelligence-insights/defence-news/land/australia-launches-optical-frequency-comb-to-support-pnt-research) | QuantX Labs (Australia) | Rubidium optical atomic clock for space | Optical frequency comb flew in Mar 2026; full clock planned for late 2026 |
| [GOACE](https://navisp.esa.int/project/details/408/show) | ESA NAVISP, Rolex Quantum, CSEM | Compact rubidium optical clock for evaluation | 27-month project started Feb 2026 |
| GNSS clock upgrades | Galileo G2, GPS IIIF, BeiDou next-gen, NavIC NVS | Improved masers, indigenous rubidium clocks, inter-satellite ranging and time transfer | In production; see GNSS sections |
| [Coordinated Lunar Time (LTC)](https://www.nasa.gov/communicating-with-missions/scan-enabling-moon-to-mars) | NASA with international partners | Time standard for the Moon | Definition under way after a 2024 White House directive |

Several GNSS operators also treat timing as its own service. China quotes BeiDou timing accuracy within 20 ns; India ties NavIC to its "One Nation, One Time" program; Iridium markets its LEO signal for timing indoors and under jamming. The next step in space clocks is optical: optical atomic clocks and laser time transfer, as in OpSTAR and NTS-3-style reprogrammable payloads, could cut the dependence on frequent ground uploads that today's GNSS architectures have.

## Lunar and cislunar navigation

Lunar PNT is moving from "use Earth GNSS at the Moon" experiments to dedicated relay-and-navigation satellites. The first dedicated services slip into 2027–2028, and the US, Europe and Japan are building to one shared standard, LunaNet. China is building a separate Queqiao network.

| Program | Lead | Role | Status (Dec 2026) |
| --- | --- | --- | --- |
| [LunaNet](https://www.nasa.gov/?p=902753) | NASA, ESA, JAXA | Interoperability spec (LNIS) for lunar comms and PNT, including the Augmented Forward Signal (AFS) | Spec published; joint Lunar Augmented Navigation Service (LANS) demo targeted for [2028–29](https://ntrs.nasa.gov/api/citations/20250003163/downloads/LANS%20Interop%20Demo-SpOps2025%20ID429%20v4Final.pdf) |
| [LCRNS / Near Space Network lunar relay](https://www.nasa.gov/?p=1019881) | NASA, Intuitive Machines (up to $4.82B, 5 satellites) | Commercial lunar relay with onboard PNT | Altus-1 first relay carries NASA's NavCube3-mini GNSS receiver (delivered Jul 2026); [first launch now projected for early 2027](https://aviationweek.com/space/space-exploration/intuitive-machines-lunar-communication-satellite-launch-plans-change), two more on IM-4 |
| [Moonlight](https://esa.int/Newsroom/Press_Releases/ESA_launches_Moonlight_to_establish_lunar_communications_and_navigation_infrastructure) | ESA, Telespazio-led consortium | Dedicated lunar comms + navigation constellation | Initial operations end 2028, full operations 2030 |
| [Lunar Pathfinder](https://www.esa.int/Applications/Satellite_navigation/Introducing_NovaMoon) | ESA, SSTL | Comms relay with GNSS weak-signal receiver experiment | Launch now planned 2027 on Firefly's Blue Ghost 2 (NASA CLPS) |
| [NovaMoon](https://www.esa.int/Applications/Satellite_navigation/Introducing_NovaMoon) | ESA | Lunar surface reference station to generate corrections for Moonlight and other services | Introduced Oct 2026 |
| LNSS | JAXA | Japanese lunar navigation satellite system | Concept, LunaNet-compatible |
| [Queqiao constellation](https://www.planetary.org/space-missions/queqiao-2-chinas-bridge-for-lunar-exploration) | CNSA / Deep Space Exploration Lab | Lunar comms + navigation for Chang'e and the ILRS | Queqiao-2 plus Tiandu-1/2 test satellites in orbit since 2024; [basic constellation around 2040](https://www.newcastleherald.com.au/story/8173560/china-to-build-satellite-system-for-space-exploration/) |

Earth GNSS already works at lunar distance. NASA and the Italian Space Agency's LuGRE receiver, on Firefly's Blue Ghost 1, [tracked GPS and Galileo for more than 111 hours in 2025](https://www.gps.gov/sites/default/files/2026-04/Parker%202026-04_CGSIC_NASA_v1.0.pdf), the first real-time GNSS fixes on the Moon. NASA's plan is phased: GNSS for transit and early operations, then GNSS plus lunar PNT services, then broad use of LunaNet services. All of it depends on a common lunar reference frame and Coordinated Lunar Time (LTC), which NASA is defining with partners.

## Cross-cutting trends, threats and what to watch

Interference is now the main force shaping PNT programs. IATA recorded a [67% rise in GNSS jamming and a 193% rise in spoofing incidents in 2025 versus 2023](https://engineeringnews.co.za/print-version/iata-highlights-current-significant-threats-to-civil-aviation-2026-03-10), concentrated around the Baltic, Black Sea, Eastern Mediterranean and Middle East. In Lithuania, spoofing cases reportedly jumped [from several hundred to more than 3,000 per month](https://www.lrt.lt/en/news-in-english/19/2862230/gps-jamming-incidents-reported-by-pilots-continue-in-lithuania-regulator-says) after jamming infrastructure expanded in Kaliningrad.

### Trends

- **Authentication everywhere.** Galileo OSNMA is live, QZSS and BeiDou authenticate, Xona and Iridium build authentication in, and EGNOS V3 adds SBAS message authentication.
- **Multi-orbit architectures.** BeiDou's next generation, the NTS-3 GEO experiment, LEO layers (Xona, TrustPoint, Celeste, CentiSpace) and SBAS GEOs all point to PNT spread across LEO, MEO and GEO rather than a single MEO layer.
- **Dual-frequency, multi-constellation by default.** L1/L5 and E1/E5a receivers are standard in phones; SBAS DFMC services arrive around 2028.
- **Reprogrammable payloads.** Galileo G2, NTS-3 and GPS IIIF can change signals and messages on orbit to answer new threats.
- **Commercial providers alongside governments.** The US has shifted resilience work toward commercial LEO (after cancelling R-GPS); Europe and China keep it mostly government-led.
- **Ground segments as the bottleneck.** OCX's cancellation shows the control segment can hold back new signals (full M-code, L5 operations) for years after the satellites fly.
- **Sovereign systems keep multiplying.** India restored NavIC, Japan is completing QZSS, Korea's KPS is in manufacture, and SBAS now covers Australia/NZ, Korea and Africa.

### What to watch, 2027–2030

1. Early 2027: Xona Pulsar beta service; Intuitive Machines' first lunar relay (Altus-1).
2. 2027: first Galileo G2 launch (L17); BeiDou next-gen pilot satellites; ESA Lunar Pathfinder.
3. FY27–2028: first GPS IIIF launch, and AEP-M readiness to fly it.
4. 2028: SouthPAN and EGNOS V3 DFMC safety-of-life milestones; Moonlight initial operations.
5. 2028–29: LunaNet LANS interoperability demonstration.
6. Sep 2029: first KPS satellite.
7. 2030–2035: Moonlight full operations (2030); KPS and next-gen BeiDou complete (2035); Xona full constellation deadline (2035).
