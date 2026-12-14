# Chapter 5. Communications systems and operators

## Overview

Satellite communications (SATCOM) connects users, networks and spacecraft when terrestrial infrastructure cannot provide the required reach, mobility or continuity. Its markets include household and enterprise broadband, television and media distribution, aircraft and maritime connectivity, mobile voice and messaging, industrial telemetry, military communications and mission data relay. These markets share spacecraft and radio technology but differ in terminals, capacity, coverage, regulation, customers and service commitments.

The sector is organized around several complementary infrastructures. Large low Earth orbit (LEO) constellations support expanding broadband and mobile services. Geostationary Earth orbit (GEO) fleets provide persistent regional capacity and established broadcast, mobility and government networks. O3b mPOWER occupies a distinctive medium Earth orbit (MEO) position for managed high-throughput services. Highly elliptical systems extend communications at high northern latitudes. Terrestrial gateways, user equipment and network management connect all of these architectures to actual customers.

This survey first establishes the services and architectures, then develops the major commercial operators, regional networks, military systems and specialized markets. Detailed orbital and frequency conventions are maintained in the reference appendices; the emphasis here is what the principal systems do and why they matter.

## 5.1 Services, orbital regimes and spectrum {#orbital-regimes-services-and-spectrum}

### The principal service markets

Fixed satellite services connect premises, remote sites and terrestrial networks. Broadcast distributes the same content to many receiving locations. Mobility serves aircraft, ships and vehicles whose connections must follow changing geography. Mobile satellite services support voice, messaging, safety and low-rate data with relatively compact equipment. Military systems add mission-specific access, protection, terminal and command requirements. Data-relay services connect other spacecraft rather than primarily serving users on Earth. [@EUT; @VIA; @IR; @WGS; @TDRS]

| Market | Typical customer | Important service distinction |
|---|---|---|
| Household and small-enterprise broadband | Individual subscriber or local business | Affordability, installation, data service and coverage at a particular address. |
| Enterprise and telecommunications backhaul | Carrier, government or large organization | Managed capacity, availability, network integration and service commitments. |
| Broadcast and media distribution | Broadcaster, platform or distribution network | Efficient delivery of common content to many sites. |
| Aviation and maritime connectivity | Airline, shipowner or service integrator | Continuous operation across routes, suitable terminals and authorized geographic access. |
| Mobile and safety communications | Individual, emergency organization or transport operator | Reachability, compact equipment, safety certification and reliable low-rate service. |
| Military communications | Armed force or government network | Mission access, interoperability, protection and integration with operational equipment. |
| Spacecraft relay | Mission operator | Contact opportunities, data latency, tracking and compatibility with mission radios or optical terminals. |

### Orbit and link characteristics

Each orbit regime supports a different service model. LEO networks need many spacecraft and frequent handovers for continuous coverage. GEO satellites hold a fixed position in the user’s sky, which suits broadcast and stable pointing. MEO trades a wider footprint than LEO against less propagation delay than GEO. Highly elliptical orbits give long dwell over high northern latitudes that equatorial GEO satellites see poorly. The [orbit reference](../appendices/orbits.md#orbit-reference) covers the geometry; the profiles below give each system’s actual orbit and fleet. [@ESAORB; @EUT; @SES; @EPS]

Delivered performance is an end-to-end property. Gateway location, routing, terminal capability, spectrum and traffic demand shape latency and user data rates as much as orbital distance does, which is why operators sell several service classes over the same fleet. [@NEX; @HUG; @SESQ]

L-band is prominent in mobile and maritime services. C-band, Ku-band and Ka-band support major fixed and broadband markets; X-band and military Ka-band are important to WGS. Frequency affects available bandwidth, antenna design, weather sensitivity and coordination requirements. A band name alone does not establish military protection, geographic authorization or a particular throughput. The [spectrum reference](../appendices/electromagnetic-spectrum.md#spectrum-conventions) distinguishes nominal letter bands from actual service allocations. [@ESABANDS; @WGS]

## 5.2 Major broadband and geostationary operators {#the-broadband-operators}

The table compares six major broadband networks: four large LEO constellations, one MEO system and one high-capacity GEO fleet. It gives each network’s operator, orbit and most recent public fleet figure. The rows use different dates and counting bases (planned, launched, active or in service); [Chapter 19](19-constellations.md#constellation-counts) defines each basis. The four LEO rows share a common date because Eutelsat’s October 2026 registration document compiles company data for them as of July 2026. Later operator updates are dated separately. [@EUTLEO; @SES; @VIA]

| Network and operator | Orbit | Fleet measure (date and counting basis) | Service status |
|---|---|---|---|
| Starlink (SpaceX) | LEO; several shells at a few hundred kilometres | 11,926 active satellites in July 2026, excluding NRO and direct-to-cell spacecraft; 4,408 first-generation and 15,000 second-generation satellites planned | In service [@EUTLEO; @SX] |
| OneWeb (Eutelsat) | LEO; about 1,200 km in 12 planes | About 650 first-generation satellites, constellation complete; 20 spares launched October 2024 | In service; 1.1 Tbps of sellable capacity reported by Eutelsat [@EUT; @EUTLEO; @EUTGEN1] |
| Amazon Leo (Amazon) | LEO | 3,232 planned; 396 launched by July 2026; more than 430 after the November 24, 2026 launch | Enterprise preview since November 2025 [@EUTLEO; @AMZ; @AMZPRE] |
| Telesat Lightspeed (Telesat; MDA Space spacecraft) | LEO | 198 planned | In development; Eutelsat’s compilation estimates service from 2027 [@EUTLEO; @MDA] |
| O3b mPOWER (SES; Boeing spacecraft) | MEO; about 8,000 km, equatorial | 13 satellites: 10 operating, and satellites 11–13 launched September 13, 2026 | In service; capacity from satellites 11–13 expected mid-2027 [@SES; @SESQ; @EUTO3B] |
| ViaSat-3 (Viasat) | GEO | Three Ka-band satellites, launched 2023, 2025 and 2026 | F1 in airline service since 2024; F2 in service over the Americas in 2026; F3 entering service over Asia-Pacific in 2026 [@VIA] |

### SpaceX Starlink

Starlink is the largest commercial satellite network and the main driver of mass-market LEO broadband. SpaceX builds the spacecraft and terminals, launches them on its own Falcon 9 rockets and operates the network, so production, launch cadence and service growth are managed inside one company. Its markets include households, enterprises, mobility and government users, with different equipment and commercial terms. [@SX; @S15; @EUTLEO]

SpaceX reported 13.6 million consumer service lines at September 30, 2026. A service line is an account measure, not a count of people or terminals. Starshield is a separate SpaceX offering for government customers built on related technology. [@SXDEF; @S21]

### Eutelsat and OneWeb

Eutelsat combines a GEO fleet serving media distribution and connectivity with OneWeb. Eutelsat’s October 2026 registration document describes OneWeb and Starlink as the only two large LEO broadband constellations then in service. OneWeb’s roughly 650 first-generation satellites fly near 1,200 km in 12 planes. They serve enterprise, mobility and government customers, mainly through distribution partners. Eutelsat plans to begin replacement (Gen1R) launches in its 2026–27 financial year. [@EUT; @EUTLEO; @EUTGEN1]

The combination lets one corporate group sell both GEO and LEO services. Terminals and subscriptions do not automatically move between the fleets; that depends on equipment, network management and the particular service. [@EUT]

### Amazon Leo

Amazon Leo, renamed from Project Kuiper in November 2025, is the third large LEO broadband network. Amazon designs and builds the satellites and customer terminals and buys launches from several providers, including 24 Ariane 6 missions contracted with Arianespace. It opened an enterprise preview in November 2025, when it had more than 150 satellites in orbit. Its Leo Ultra terminal is rated at up to 1 Gbps download and 400 Mbps upload. [@S24; @AMZPRE; @AMZ]

The November 24, 2026 Ariane 6 launch brought the constellation to more than 430 satellites, against the 3,232 planned. The network was therefore early in deployment at the edition cutoff, and customer access also depends on ground infrastructure, authorization and compatible equipment. [@AMZ; @EUTLEO]

### SES and Intelsat

SES is a major operator across GEO and MEO; its name derives from Société Européenne des Satellites. Its acquisition of Intelsat, completed on July 17, 2025, created a fleet of about 90 GEO and nearly 30 MEO satellites serving media, enterprise, mobility and government markets. The Intelsat name survives in subsidiaries and U.S. government contracts, so the corporate owner and the named contractor can differ. [@S26; @PTSG]

### Viasat and Inmarsat

Viasat supplies broadband capacity and equipment across fixed, aviation, maritime and government markets. ViaSat-3 is its three-satellite Ka-band GEO fleet. F1 launched in 2023 and has served airline customers since 2024. F2 launched in 2025 and entered service in 2026, providing more than 1 Tbps over the Americas. F3 launched in 2026 to serve Asia-Pacific. Inmarsat adds an established mobility and safety-services heritage to the portfolio. [@VIA; @NEX]

Inmarsat’s NexusWave bonds connections from several networks, including ViaSat-3 capacity, into one managed maritime service. The ship operator buys a delivered connection, equipment and support rather than access to a particular satellite. [@NEX]

### Telesat Lightspeed

Telesat, a Canadian operator, is developing Lightspeed as a 198-satellite LEO network for business and government customers, with MDA Space building the spacecraft. Its 2026 landing-station announcements in Quebec and Saskatchewan concern the ground network rather than the start of service. Eutelsat’s compilation estimates commercial service from 2027. [@MDA; @TELS; @EUTLEO]

## 5.3 O3b mPOWER and the MEO service niche {#o3b-mpower-in-the-market}

O3b mPOWER occupies a distinctive niche between LEO broadband and GEO capacity. SES operates its 13 Boeing-built satellites in an equatorial MEO near 8,000 km. That geometry needs far fewer spacecraft than LEO for broad coverage and has shorter propagation paths than GEO. Eutelsat’s registration document gives the trade-offs as higher latency than LEO and reduced coverage at high latitudes. SES sells the capacity as a managed service to telecommunications carriers, governments, cruise lines, airlines and other institutional customers. [@SES; @BOE; @EUTO3B]

Boeing builds the satellites on its 702X platform. Their software-defined payload lets SES steer beams and reallocate capacity in real time as demand shifts. Boeing is applying a hardened version of the same payload architecture to the Space Force’s WGS-11, WGS-12 and Evolved Strategic SATCOM satellites. [@BOE]

O3b means “the other three billion,” referring to people underserved by terrestrial connectivity; mPOWER identifies the second generation, which follows 20 first-generation O3b satellites. Commercial service began in 2024. Satellites 11–13 launched on a Falcon 9 on September 13, 2026, joining 10 already in operation. SES’s November 2026 results expected their capacity to be available from mid-2027. [@SES; @SESQ; @EUTO3B]

## 5.4 China and other regional operators {#china-and-regional-operators}

China’s communications portfolio spans established GEO broadcast and mobile services, spacecraft relay and new LEO broadband networks. The coexistence of these systems is important: a satellite-capable handset, a television distribution service and a satellite-internet launch can involve entirely different operators and architectures. [@CNH; @CT; @SATNET]

| System or operator | Architecture and role | Why it matters |
|---|---|---|
| Guowang / China SatNet | National satellite-internet initiative associated with China Satellite Network Group | A major state-backed route to large-scale LEO broadband infrastructure. |
| Qianfan / SpaceSail / Thousand Sails | Separate Shanghai-backed LEO broadband initiative | Adds another industrial and service-development pathway; MIIT reported 256 satellites in September 2026. |
| Tiantong / China Telecom | GEO mobile satellite communications; CAST appears as spacecraft developer and China Telecom as service organization | Extends mobile connectivity beyond terrestrial coverage using a different architecture from LEO broadband. |
| China Satcom / Zhongxing | Established communications and broadcast services | Supplies regional capacity and media distribution through an operator distinct from China SatNet. |
| Tianlian | Spacecraft data-relay family | Supports missions whose communications customer is another spacecraft. |

Guowang and Qianfan have different institutional relationships and should not be merged into one deployment count. China Satcom’s similarly translated name can also be confused with China SatNet, despite their different portfolios. The principal distinction is among network development, established regional services and mission relay. [@SATNET; @QF; @CSAT; @CT]

China’s military communications portfolio includes systems publicly associated with the Fenghuo and Shentong names. Congressional testimony in 2024 described likely relationships between these designations and satellites publicly listed under ChinaSat names. Those associations were assessments, not proof that every spacecraft carrying a commercial-looking designation had the same military role. Public evidence should identify the source of such judgments. [@PLACom]

Other regional operators remain significant alongside the largest global networks. India’s GSAT-N2, also called GSAT-20, is a NewSpace India Limited high-throughput mission for broadband and in-flight connectivity over India. Russia’s Russian Satellite Communications Company operates the Express fleet for broadcast and data services. In the United Arab Emirates, Space42’s portfolio includes Yahsat and Thuraya names associated with fixed and mobile communications. These providers connect national requirements and regional markets to the broader satellite industry. [@GSAT; @RSS; @UAE]

## 5.5 U.S. military communications families {#u.s.-military-communications-families}

Military satellite communications (MILSATCOM) is a portfolio of complementary services. Wideband networks carry high volumes of information; narrowband systems support users with mobile or constrained equipment; protected systems emphasize continuity under specified threats and operating conditions. Strategic and tactical users can have different requirements even within the protected category. Commercial services supplement this portfolio but do not automatically reproduce its specialized access and protection features. [@WGS; @MUOS; @AEHF; @S49]

| System or program | Orbit and service | Builder and fleet | Status |
|---|---|---|---|
| Wideband Global SATCOM (WGS) | GEO; X- and Ka-band wideband for U.S. and partner forces | Boeing; WGS-11 and WGS-12 in production | Operational, with multinational partner participation [@WGS; @WGSP; @BOE] |
| Mobile User Objective System (MUOS) | GEO; UHF narrowband for mobile users, for the Space Force and Navy | Lockheed Martin; four active satellites and one on-orbit spare, launched 2012–2016 | Operational; Space Systems Command (SSC) reported a June 2026 life-extension award to Boeing for spacecraft 6 and 7 [@LMMUOS; @MUOS] |
| Advanced Extremely High Frequency (AEHF) | GEO; protected communications for strategic and tactical users, succeeding Milstar | Lockheed Martin, with Northrop Grumman payload contributions | Operational [@AEHF; @LM] |
| Evolved Strategic SATCOM (ESS) | Strategic protected-communications modernization | Boeing; initial spacecraft award from Space Systems Command in 2025 | In development [@ESS; @BOE] |
| Protected Tactical SATCOM – Global (PTS-G) | Protected tactical communications | Initial June 2026 awards to Viasat and Intelsat General Communications for spacecraft and associated work | In development [@PTSG] |
| Enhanced Polar System–Recapitalization (EPS-R) | Highly elliptical orbit; protected payloads for high northern latitudes | U.S. payloads hosted on Space Norway’s Arctic Satellite Broadband Mission (ASBM) spacecraft | Extends protected service in the Arctic [@EPS] |

MUOS works like a cellular network for military radios. Lockheed Martin reports that its satellites connect through four ground relay stations to more than 67,000 military user terminals. Across all these systems, terminals, network control, access authorization and training determine whether a unit can use the capacity, and each new spacecraft generation must coexist with older terminals. [@LMMUOS; @AEHF; @WGS; @PTSG]

## 5.6 Allied systems and shared access {#how-allies-obtain-service}

[]{#europe-has-two-current-secure-connectivity-stories}

Allies obtain satellite communications through several models: national spacecraft, hosted payloads, capacity purchases, multinational participation and pooled service arrangements. These models differ in control, industrial participation and dependence on partners. They can coexist within one country’s portfolio. [@UK; @EPS; @NATO]

| Program or arrangement | Principal participants | Institutional and service significance |
|---|---|---|
| Skynet | United Kingdom; Airbus and service contractors | A national military communications program combining spacecraft acquisition, ground infrastructure and service delivery. |
| Syracuse IV | France and its defense procurement and industrial organizations | National protected military communications with spacecraft and ground modernization. |
| SpainSat NG | Spain, Hisdesat and European industry | Government and military communications; spacecraft-generation and ground-service work remain distinct. |
| NATO NSS6G | Participating nations and NATO communications authorities | Alliance access to national capacity rather than a separate NATO-owned global fleet. |
| ASBM / EPS-R | Norway and hosted-payload customers, including the United States | High-latitude service through a shared spacecraft architecture. |
| EU GOVSATCOM | European Union and participating capacity providers | Pooled or arranged access to existing governmental communications resources. |
| IRIS² | European Union and SpaceRISE industrial consortium | A developing multi-orbit secure-connectivity infrastructure implemented through a concession. |

Skynet 6 illustrates the distinction between buying spacecraft and buying operations or support. Airbus builds Skynet 6A, while a Babcock-led team holds service-delivery responsibilities. France’s Syracuse IV and Spain’s SpainSat NG similarly involve spacecraft, ground equipment and service organizations whose names appear at different stages. [@UK; @SYR; @SPAIN]

EU GOVSATCOM and IRIS² address related needs through different mechanisms. GOVSATCOM brings capacity and access arrangements together; IRIS² develops new infrastructure. The Commission’s August 2026 implementation description assigned 330 of 348 planned satellites to LEO and 18 to MEO, with first launches targeted for 2029. These are planning figures and targets, not an operating-fleet inventory. [@POOL; @EU26]

## 5.7 Mobile, direct-to-device, safety and industrial services {#handsets-safety-services-and-small-messages}

Mobile satellite communications remains important where modest data volumes, reachability and suitable equipment matter more than broadband capacity. Iridium’s network flies at about 780 km, with each satellite cross-linked to four others and orbits that converge over the poles, giving coverage at high latitudes. It has operated since 1998, and Iridium replaced every satellite by 2019 without interrupting service. It supports maritime and other mobile users, including certified safety services. Inmarsat’s established mobility portfolio serves shipping and aviation. Globalstar supports mobile and specialized connectivity, including infrastructure used by Apple’s emergency satellite service. [@IRNET; @IR; @NEX; @APL]

Direct-to-device (D2D) services connect ordinary handsets through partnerships between satellite operators and mobile carriers. The phrase covers emergency messaging, selected applications and broader data service. In March 2024 the FCC adopted a framework for this “supplemental coverage from space” (SCS), under which a satellite operator can use mobile spectrum leased from a terrestrial carrier. SpaceX’s Starlink Direct to Cell and T-Mobile’s T-Satellite offering connect satellite capacity to a carrier relationship. Amazon reported in November 2026 that it had filed with the FCC for up to 5,105 additional satellites for direct-to-device service. [@FCC; @CELL; @AMZ]

AST SpaceMobile builds BlueBird satellites with very large phased-array antennas for links to unmodified phones. It has made voice, video and 5G test calls with partner carriers since 2023, including a March 2026 video call in Ireland with Vodafone Ireland. The company says 45–60 satellites would give continuous coverage of selected markets and about 90 would give continuous worldwide service. A demonstrated call, carrier availability and full deployment are separate milestones. [@AST]

| Offering | User experience or application | Important limit on comparison |
|---|---|---|
| T-Satellite | Messaging and supported applications through T-Mobile and Starlink | Availability depends on the carrier offering, device and authorization. |
| AST SpaceMobile / BlueBird | Test calls with partner carriers since 2023; 45–60 satellites planned for continuous coverage of selected markets | A successful call is evidence of a demonstration, not complete continuous coverage. |
| Emergency SOS via satellite | Emergency messaging using Apple’s interface and Globalstar infrastructure | The service includes ground and response integration, not only a spacecraft link. |
| ORBCOMM / SKYWAVE | Industrial tracking, equipment monitoring and small-message services | Device power, coverage and integration with terrestrial connectivity can matter more than peak rate. |

Internet of Things services connect equipment, cargo and remote infrastructure. Satellite-cellular modules can switch among available networks, giving customers a broader operating area without requiring high-rate broadband at every device. ORBCOMM’s SKYWAVE products illustrate this market. These services are strategically relevant because widely distributed infrastructure can depend on small, repeated messages for monitoring and logistics. [@IOT]

## 5.8 Ground infrastructure, data relay and lunar communications {#ground-infrastructure-and-mission-relay}

[]{#why-this-distinction-carries-into-cislunar-space}

The communications chain includes user terminals, gateways, terrestrial backhaul, network management and customer support. Hughes’ JUPITER ground platform illustrates the importance of gateway and terminal technology to delivering satellite service. A carrier or government customer may obtain a managed connection whose underlying space and ground elements come from several suppliers. [@HUG; @NEX]

Spacecraft relay serves a different customer. NASA’s Tracking and Data Relay Satellites (TDRS) provide communications paths for supported missions in Earth orbit. Europe’s European Data Relay System (EDRS) uses relay infrastructure, including optical links, to move observations from Earth-observation spacecraft toward ground users. China’s Tianlian performs a spacecraft-relay role within its national portfolio. Such systems increase contact opportunities and reduce dependence on a mission’s direct passes over individual ground stations. [@TDRS; @EDRS; @CNH]

The Deep Space Network provides tracking and communications for distant missions through geographically distributed ground complexes. Lunar relays add space-based visibility where direct Earth contact is unsuitable or unavailable. Queqiao-2 supported Chang’e-6, while Lunar Pathfinder, Moonlight and NASA’s lunar service procurements pursue additional capabilities. LunaNet addresses interoperability across communications and navigation services rather than one monolithic constellation. [@DSN; @LUNAR; @S37; @S38; @NAVSURV57; @NAVSURV59]

## 5.9 Industry direction and enduring dependencies {#industry-direction}

The principal trends are growing LEO capacity, multi-orbit service integration, direct-to-device partnerships, more adaptable payloads, consolidation among established operators and closer government use of commercial services. These trends broaden customer choice but also increase the importance of terminals, software, distribution agreements and service continuity. A combined corporate portfolio can contain several networks with different technical and contractual boundaries. [@S26; @EUT; @CELL; @S49]

The enduring constraints are equally important. Spectrum and national authorization govern where service can be offered. Gateways and terrestrial links determine how traffic reaches wider networks. Terminals must be affordable, compatible and appropriate to the operating environment. Large fleets require replenishment and safe operations, while GEO and specialized systems depend on long-life hardware and continuing ground support. The communications market is therefore best understood as an end-to-end infrastructure business with multiple architectures and customer classes. [@ITU; @FCC; @HUG; @S2]

## Summary

Satellite communications comprises several large, complementary markets. LEO broadband is led by Starlink, with nearly 12,000 active satellites in mid-2026. OneWeb’s complete first-generation fleet of about 650 serves mainly business and government customers, while Amazon Leo was early in deployment at the edition cutoff. SES’s 13-satellite O3b mPOWER supplies a distinctive managed MEO service, and GEO operators such as SES and Viasat support broadcast, mobility and institutional connectivity. U.S. military networks provide specialized wideband (WGS), narrowband (MUOS) and protected (AEHF, with ESS and PTS-G in development) capabilities. Mobile safety services such as Iridium, direct-to-device offerings, industrial messaging and spacecraft relay remain important alongside consumer broadband.

The significance of a system lies in the service it delivers to particular users. Orbit, spectrum and payload capacity shape that service, but terminals, gateways, licensing, integration and operating commitments determine whether users can obtain it. Fleet counts indicate scale only when read with their date and counting basis.
