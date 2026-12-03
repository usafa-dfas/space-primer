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

LEO spacecraft have shorter propagation paths but move rapidly relative to a ground user. Continuous service requires multiple spacecraft, handovers and coordinated coverage. GEO spacecraft remain near a fixed longitude in the user’s sky and provide broad regional footprints, supporting stable pointing and broadcast distribution. MEO can combine wider footprints than LEO with less propagation delay than GEO. Highly elliptical orbits provide long dwell over northern service regions that have unfavorable geometry to equatorial GEO satellites. [@ESAORB; @EUT; @SES; @EPS]

Latency is an end-to-end network characteristic. Orbital distance contributes to propagation time, but routing, gateway location, processing and terrestrial connections also matter. Similarly, satellite capacity does not directly determine the rate available to every user: spectrum, terminal capability, traffic demand and resource allocation shape delivered performance. These distinctions explain why operators sell different service classes over the same fleet. [@NEX; @HUG; @SESQ]

L-band is prominent in mobile and maritime services. C-band, Ku-band and Ka-band support major fixed and broadband markets; X-band and military Ka-band are important to WGS. Frequency affects available bandwidth, antenna design, weather sensitivity and coordination requirements. A band name alone does not establish military protection, geographic authorization or a particular throughput. The [spectrum reference](../appendices/electromagnetic-spectrum.md#spectrum-conventions) distinguishes nominal letter bands from actual service allocations. [@ESABANDS; @WGS]

## 5.2 Major broadband and geostationary operators {#the-broadband-operators}

### SpaceX Starlink

Starlink is a major driver of the shift toward mass-market LEO broadband. SpaceX combines spacecraft production, launch, terminals, software and network operations, allowing deployment and service growth to be managed within one company. The constellation uses multiple orbital shells at several hundred kilometres altitude. Its markets include households, enterprises, mobility and government users, with different equipment and commercial arrangements. [@SX; @S15]

The company reported 13.6 million consumer service lines at September 30, 2026. A service line is an account-related measure, not a count of individual people, terminals in every market or satellites. Its significance is evidence of a large recurring-service business supported by a continually replenished space and ground network. Starshield is a separate SpaceX offering for government customers that draws on related technologies; it should not be treated as simply another consumer subscription label. [@SXDEF; @S21]

### Eutelsat and OneWeb

Eutelsat combines an established GEO fleet with the OneWeb LEO constellation. Its GEO business includes media distribution and connectivity, while OneWeb emphasizes enterprise, mobility and government service through partners. OneWeb’s first-generation spacecraft operate near 1,200 km, giving the network a different footprint and constellation geometry from lower-altitude broadband systems. [@EUT; @ONEWEBORB]

The combination is important because customers can obtain services associated with more than one orbital regime through a single corporate group and its distribution relationships. It does not mean that every terminal or subscription can switch freely between fleets. Integration depends on equipment, network management and the particular service offering. Eutelsat’s consolidated financial results also combine businesses with different growth, customer and operating characteristics. [@EUT]

### Amazon Leo

Amazon Leo, formerly Project Kuiper, is a developing LEO broadband network intended to supply consumer, enterprise and institutional connectivity. Its importance lies in adding another large supplier with resources to develop spacecraft, terminals and a global distribution ecosystem. Amazon’s enterprise preview identifies terminal and service offerings, while launch announcements document the build-out of the space segment. [@S24; @AMZPRE]

The November 24, 2026 launch brought the company’s reported deployment to more than 430 satellites. That is a dated deployment measure within a larger planned network, not evidence that the complete design constellation or every intended service region was operational. As with other broadband systems, customer access depends on ground infrastructure, authorization and compatible equipment as well as spacecraft in orbit. [@AMZ]

### SES and Intelsat

SES is a major operator across GEO and MEO communications. Its name derives from Société Européenne des Satellites. The July 2025 completion of its Intelsat acquisition expanded a portfolio serving media, enterprise, mobility and government markets. Intelsat remains visible in subsidiary and program names, including U.S. government contracting, so corporate ownership and the named legal provider should be distinguished. [@S26; @PTSG]

SES’s significance is the combination of broad geostationary capacity, established institutional customers and a dedicated MEO broadband system. GEO satellites continue to support persistent regional and broadcast services, while O3b mPOWER addresses managed capacity with different propagation and coverage characteristics. The MEO system deserves its own profile because it is a distinctive service architecture rather than simply a smaller version of a LEO constellation. [@SES; @SESQ]

### Viasat and Inmarsat

Viasat supplies broadband capacity and equipment across fixed, aviation, maritime and government markets. ViaSat-3 is its high-capacity GEO satellite family. Its second flight unit launched in 2025 and entered service in 2026, illustrating the distinction between hardware deployment and usable commercial capacity. Inmarsat adds an established mobility and safety-services heritage to the wider portfolio. [@VIA; @NEX]

NexusWave combines connectivity from multiple networks into a managed maritime offering. For the ship operator, the relevant product is the delivered connection, equipment, support and service commitment, not ownership of a particular spacecraft. This integration model is important as customers seek continuity across routes and different types of available capacity. [@NEX]

### Telesat Lightspeed

Telesat is a Canadian operator developing Lightspeed as an enterprise-oriented LEO network. MDA Space supplies the spacecraft, while terrestrial landing stations and network infrastructure form part of the deployment. Its 2026 announcements concerning sites in Quebec and Saskatchewan document ground-network development rather than the start of commercial constellation service. [@MDA; @TELS]

Lightspeed’s significance is additional supplier choice for institutional connectivity and a substantial spacecraft-manufacturing program. Its service model, manufacturing arrangements and development status distinguish it from established consumer broadband networks. Planned capacity should remain separate from the inventory already accepted for service. [@TELS; @MDA]

## 5.3 O3b mPOWER and the MEO service niche {#o3b-mpower-in-the-market}

**O3b mPOWER occupies a distinctive strategic niche between LEO broadband and GEO capacity.** Operating near 8,000 km, its spacecraft combine relatively broad service footprints with shorter propagation paths than geostationary systems. SES uses this architecture for substantial managed capacity serving telecommunications backhaul, governments, ships, aircraft and other institutional customers. The relevant comparison is a complete managed service, including terminals and ground integration, rather than the satellite’s altitude in isolation. [@SES; @BOE; @SESQ]

Boeing builds the 702X spacecraft. The system’s digital payload and capacity-management approach support allocation of resources to different service demands. This is significant for customers that require concentrated capacity, predictable service and integration with larger networks. It complements rather than erases the roles of high-volume LEO connectivity and persistent GEO coverage. [@BOE; @SES]

O3b means “the other three billion,” referring to people underserved by terrestrial connectivity; mPOWER identifies the second generation. Commercial service began in 2024. Spacecraft 11–13 launched in September 2026, with their added capacity forecast for mid-2027 in SES’s November results. The network was already operating while these additional spacecraft moved through launch and commissioning. [@SES; @SESQ]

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

| System or program | Architecture and principal role | Supplier, modernization or service context |
|---|---|---|
| Wideband Global SATCOM (WGS) | GEO X-band and Ka-band wideband communications for U.S. and partner users | Boeing is a spacecraft supplier; multinational participation gives the system an enduring allied dimension. [@WGS; @WGSP] |
| Mobile User Objective System (MUOS) | GEO narrowband communications for mobile users with compatible equipment | An established service with spacecraft life-extension procurement; SSC awarded Boeing work on spacecraft 6 and 7 in June 2026. [@MUOS] |
| Advanced Extremely High Frequency (AEHF) | GEO protected communications for strategic and tactical users, succeeding Milstar | Lockheed Martin built spacecraft with Northrop Grumman payload contributions. [@AEHF; @LM] |
| Evolved Strategic SATCOM (ESS) | Strategic protected-communications modernization | SSC awarded Boeing initial spacecraft work in 2025; an acquisition award is not operational acceptance. [@ESS] |
| Protected Tactical SATCOM – Global (PTS-G) | Protected tactical communications development | Initial June 2026 awards to Viasat and Intelsat General Communications cover spacecraft and associated work. [@PTSG] |
| Enhanced Polar System–Recapitalization (EPS-R) | Protected communications payloads on highly elliptical host spacecraft | Hosted by Space Norway’s ASBM, extending service at northern latitudes. [@EPS] |

The space segment is only one part of military usability. Terminals, network control, access authorization, training and interoperability determine whether a unit can employ the available capacity. A new spacecraft generation can coexist with older terminals, and a protected waveform is useful only where the complete communications chain supports it. Modernization therefore concerns the network and user population as well as satellite replacement. [@AEHF; @WGS; @PTSG]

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

Mobile satellite communications remains important where modest data volumes, reachability and suitable equipment matter more than broadband capacity. Iridium’s near-polar LEO network supports maritime and other mobile services, including certified safety offerings. Inmarsat’s established mobility portfolio serves shipping and aviation. Globalstar supports mobile and specialized connectivity, including infrastructure used by Apple’s emergency satellite service. [@IR; @NEX; @APL]

Direct-to-device (D2D) services seek to connect handsets through satellite and terrestrial mobile partnerships. The phrase covers several capabilities, from emergency messaging to selected applications and broader data-service ambitions. SpaceX’s Starlink Direct to Cell and T-Mobile’s T-Satellite offering connect satellite capacity to a carrier relationship. AST SpaceMobile develops large-aperture satellite technology for links to conventional handsets and has demonstrated calls with partner networks. Demonstrated service, carrier availability and full network deployment remain separate milestones. [@CELL; @AST; @FCC]

| Offering | User experience or application | Important limit on comparison |
|---|---|---|
| T-Satellite | Messaging and supported applications through T-Mobile and Starlink | Availability depends on the carrier offering, device and authorization. |
| AST SpaceMobile / BlueBird | Demonstrated mobile connectivity with partner carriers | A successful call is evidence of a demonstration, not complete continuous coverage. |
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

Satellite communications comprises several large, complementary markets. Starlink and other LEO networks expand broadband access; established GEO operators support broadcast, mobility and institutional connectivity; O3b mPOWER supplies a distinctive managed MEO service; regional and polar systems address geographic needs; and military networks provide specialized wideband, narrowband and protected capabilities. Mobile safety, industrial messaging and spacecraft relay remain important alongside consumer broadband.

The significance of a system lies in the service it delivers to particular users. Orbit, spectrum and payload capacity shape that service, but terminals, gateways, licensing, integration and operating commitments determine whether users can obtain it. Comparing these complete offerings is more informative than ranking satellites or operators by one fleet or capacity number.
