# Chapter 19. Constellations

## Overview

A constellation is an arrangement of spacecraft intended to deliver a combined capability. Its significance lies in the service produced by their geometry, payloads, ground infrastructure and operating rules. Broadband networks seek continuous connections and usable capacity; navigation systems need simultaneous ranging signals; imaging fleets seek useful sampling; weather systems combine repeated regional views with global measurements; military architectures distribute sensing and transport. Counting spacecraft alone does not compare those outcomes.

This chapter surveys the principal constellation families, operators and architectural choices. It gives particular attention to broadband and direct-to-device networks, navigation, Earth observation, weather, and military transport and tracking. It distinguishes a design population from spacecraft authorized, contracted, launched, available on orbit or accepted for service. Detailed operator histories and changing inventories retain their main passages in Chapters 5–8; the purpose here is a stand-alone map of the architectures and the capabilities they produce. [@SX; @EUT; @GNSS; @COPERNICUS; @S6]

## 19.1 What the constellation must accomplish {#constellation-mission-map}

Orbit height sets important distances and footprints, but plane arrangement, inclination, spacing, payload capability and ground access determine much of the service. A broadband satellite handing traffic to its successor solves a different problem from a receiver measuring four navigation signals or a radar fleet collecting a target twice under suitable geometry. More spacecraft can improve opportunities while leaving a ground or user-equipment bottleneck unchanged. [@ESAORB; @GPSORB; @SENTORB; @NSNGROUND]

The mission map compares the capability rather than equating fleet size with performance.

| Family | Major systems or operators | Main constellation objective |
|---|---|---|
| Broadband and managed connectivity | Starlink, OneWeb, O3b mPOWER, Amazon Leo, Telesat Lightspeed and Chinese networks | Continuous access, coverage and usable capacity for defined customer markets |
| Mobile and direct-to-device | Iridium, Globalstar, SpaceX Direct to Cell, AST SpaceMobile | Reach compatible terminals or phones with supported services |
| Global and regional navigation | GPS, Galileo, BeiDou, GLONASS, QZSS and NavIC | Simultaneous signals with useful geometry, time and integrity |
| Observation and information services | Planet, Vantor, BlackSky, ICEYE, Capella and HawkEye 360 | Sampling, detail, delivery time and mission-specific measurements |
| Weather and environmental monitoring | GOES, JPSS, Meteosat, Metop, Himawari, Fengyun and partner missions | Complementary persistent and global observations |
| Military transport and tracking | Proliferated Warfighter Space Architecture and associated users | Distributed data movement, sensing and operational integration |

A constellation can combine functions or operate as part of a larger federation. International weather observations, for example, support a shared information system without becoming one globally commanded fleet. Likewise, purchasing capacity across several operators is a service relationship spanning several networks, not necessarily one jointly controlled constellation. [@GOES; @METOP; @NATO; @S49]

## 19.2 Broadband: different orbital and commercial models {#constellation-broadband}

Starlink combines SpaceX spacecraft production, launch and network operation. Its low Earth orbit (LEO) architecture uses multiple shells and inclinations, with user links, gateways and optical intersatellite connections contributing to the service. Its significance is broad commercial reach and a production/replenishment model tied to the operator's own launch capability. Coverage, capacity and user access still depend on network design, national permissions and supported terminals. [@SX; @S15]

OneWeb's first-generation design uses a 648-spacecraft baseline near 1,200 km in near-polar planes. That is a design measure, not a statement that exactly 648 satellites are simultaneously providing service. Within Eutelsat's portfolio, OneWeb emphasizes distribution and managed connectivity through partners, including mobility, enterprise and government markets. Its arrangement and ground architecture differ from Starlink even where they serve overlapping users. [@EUT; @ONEWEBORB; @ONEWEBMAKE]

SES's O3b mPOWER occupies a distinctive medium Earth orbit (MEO) niche near 8,000 km. Its broad footprints, digitally managed capacity and propagation distances bridge characteristics associated with lower and geostationary networks. It serves managed connectivity customers through a smaller fleet than a global LEO broadband system, while equatorial geometry and terminal requirements shape its addressable service. It should not be described as simply a reduced-size Starlink. [@SES; @BOE]

Amazon Leo, formerly Project Kuiper, adds another large LEO deployment and user-equipment ecosystem. Telesat Lightspeed targets managed enterprise, government and mobility connectivity through its developing LEO architecture. Europe's IRIS² is a secure-connectivity program with planned LEO and MEO elements and a concession structure. These programs matter for future capacity and supplier diversity, while their order books, deployment and customer-service milestones must remain separately dated. [@S24; @AMZ; @AMZPRE; @TELS; @MDA; @EU26]

China's Guowang is associated with China Satellite Network Group; Qianfan is a separate Shanghai-backed initiative associated with the SpaceSail brand. Their different institutional relationships and deployment streams should not be merged into one inventory. National broadband ambitions, satellite manufacturing and repeated launch demand reinforce one another, but a launched batch and an accepted regional or global service are different achievements. [@SATNET; @QF]

| Architecture | Representative networks | Distinctive service and operating implication |
|---|---|---|
| Proliferated LEO broadband | Starlink, OneWeb and other large LEO programs | Many moving spacecraft and frequent handovers; coverage and capacity vary with shell and ground design |
| Managed MEO broadband | O3b mPOWER | Broader footprints and different propagation/terminal trades, with a concentrated managed-service model |
| GEO communications fleet | SES, Eutelsat, Viasat and regional operators | Persistent regional positions and established terminal/service ecosystems |
| Multiorbit service | Operator and integrator combinations | Service continuity depends on compatible terminals, contracts, routing and actual capacity in each layer |

Geostationary Earth orbit (GEO) fleets remain important even when they are not uniformly spaced constellations. Their spacecraft, beams and orbital positions support different regional services. A multiorbit label can mean integrated operation or simply access to several products; the user's actual switching and service arrangements establish the difference. [@SES; @EUT; @VIA; @S49]

## 19.3 Mobile satellite and direct-to-device networks {#constellation-mobile}

Iridium's baseline architecture uses 66 operating positions in near-polar LEO around 780 km, with additional spacecraft supporting continuity. Crosslinks and high-latitude geometry are central to its global mobile role. Its voice, data, safety and positioning-related offerings require different equipment and service support. Globalstar uses a different LEO architecture and gateway relationship, serving mobile connectivity and supported handset partnerships. Their network names should not imply interchangeable phones or coverage conditions. [@IR; @IRORBIT; @GLOB; @APL]

Direct-to-device (D2D) services seek ordinary-handset or broadly available device access, subject to network support, partner spectrum and jurisdiction. SpaceX's Direct to Cell partnership ecosystem and AST SpaceMobile's large-array spacecraft illustrate different architectures in this market. A satellite's ability to establish a test connection is distinct from a widely available subscription, and messaging, voice and broadband have different capacity requirements. [@CELL; @AST]

The constellation question is how satellite coverage, terrestrial mobile-network integration and compatible users combine. A phone may need a clear view, supported software and an eligible service region even if its radio hardware is suitable. Dedicated satellite phones and emergency messaging therefore remain distinct products within the wider mobile market. [@IR; @APL; @CELL]

## 19.4 Navigation: geometry, time and independent systems {#constellation-navigation}

Global navigation satellite systems (GNSS) provide timed signals from several spacecraft to a receiver. The Global Positioning System (GPS) baseline has 24 slots in six MEO planes around 20,200 km; operational support can use additional spacecraft. Galileo's constellation operates near 23,222 km, while GLONASS uses a roughly 19,100 km MEO family. These orbital arrangements provide broad footprints and simultaneous signals, rather than a continuous communications handover session. [@GPSORB; @GALORB; @GNSS]

BeiDou combines MEO, inclined geosynchronous and geostationary components. That geometry connects global navigation with regional services. Japan's Quasi-Zenith Satellite System (QZSS) emphasizes favorable visibility over Japan through inclined geosynchronous and GEO spacecraft, while Navigation with Indian Constellation (NavIC) serves India and its surroundings through another regional mixed-orbit design. Neither should be compared with GPS by spacecraft count alone. [@BDSORB; @QZSSORB; @NAVIC]

Multiple constellations can improve receiver geometry and availability when the equipment supports them. Navigation accuracy and integrity also depend on clocks, ephemerides, signals, corrections and receiver operation. A healthy satellite inventory is not identical to a user's available satellite count under terrain, buildings or interference. Chapter 6 develops the signal, augmentation and alternative positioning, navigation and timing (PNT) portfolio in detail. [@GPSMOD; @S47; @WAAS]

## 19.5 Observation and weather: different kinds of revisit {#constellation-observation}

PlanetScope emphasizes frequent land monitoring, while WorldView and Vantor's wider portfolio emphasize detailed imagery and spatial intelligence. BlackSky connects repeated collection with monitoring and analytics. For optical systems, tasking opportunities and cloud-free useful observations are different quantities. A nominal daily revisit is not a guarantee of a daily usable image over every customer target. [@PLANETW; @S27; @BLACKSKY]

ICEYE and Capella provide radar observation opportunities through cloud and darkness. Their useful collection depends on orbital geometry, imaging mode and available resources. HawkEye 360 uses radio-frequency measurements to develop geospatial information, a different observable from an image. Fleet design should be compared against the product required: surface detail, change, deformation, emissions or other information. [@ICEYE; @CAPELLA; @HAWKEYE]

Public missions supply another kind of infrastructure. Landsat and the Copernicus Sentinel families prioritize systematic measurement and continuity. Sentinel-1 and Sentinel-2 are different radar and optical missions, not interchangeable spacecraft that should be summed into one homogeneous imaging capacity. NISAR adds a distinct radar measurement strategy rather than another copy of an existing commercial fleet. [@LAND; @COPERNICUS; @S46]

Weather architectures combine GEO systems such as GOES, Meteosat and Himawari with polar systems such as JPSS and Metop. China's Fengyun program likewise spans orbit families. Persistent regional imagery tracks evolving conditions; global soundings feed numerical forecasting. Redundancy and international data exchange add value beyond the number of spacecraft directly over a region. [@GOES; @MTG; @HIMAWARI; @JPSS; @METOP; @S30]

## 19.6 Military transport, warning and tracking {#constellation-military}

The U.S. Space Development Agency's Proliferated Warfighter Space Architecture (PWSA) distributes functions across LEO layers and successive acquisition tranches. The PWSA Transport Layer supplies data movement; the PWSA Tracking Layer supplies sensing for missile-related missions. Different suppliers contribute to one architecture under defined interfaces. A spacecraft's layer, tranche and accepted capabilities matter more than its inclusion in an undifferentiated total. [@S6; @S12; @S13]

Proliferation can reduce dependence on an individual spacecraft and create more observing or routing opportunities. The operational outcome also depends on crosslinks, ground entry, processing, security and interfaces to users. Procurement of a stated number of spacecraft establishes an industrial commitment; it does not by itself establish continuous defense-quality tracking or a fully integrated tactical data service. [@SDA; @S14; @S49]

Higher-orbit warning systems, protected communications and GPS remain complementary parts of the military portfolio. Their functions and access conditions differ from a commercial LEO connection. Allied or commercial capacity can broaden the portfolio through actual agreements and compatible equipment, while sovereign control and priority obligations retain their own significance. [@S10; @AEHF; @GPSMOD; @NATO]

## 19.7 Reading population claims and sustaining a fleet {#constellation-counts}

A useful population statement includes its date, configuration and counting unit. The categories below describe different evidence and should not be combined into one league table.

| Population measure | What it establishes | What it does not establish alone |
|---|---|---|
| Proposed design | Intended architecture or planning scale | Authorization, financing or an accepted service |
| Authorized | Permission under a specified regulatory decision | Manufacture, launch or customer access in every country |
| Contracted | Defined obligations for hardware or service | Delivery, orbit insertion or commissioning |
| Launched | Spacecraft carried on recorded flights | Survival, useful orbit or current health |
| On orbit / cataloged | Objects present under the source's definition | Working payloads or acceptance into a service |
| Operational / available | Usable spacecraft under a stated operator definition | Uniform capacity or performance for every user |

The distinction also applies to replacements and generations. A new spacecraft can add capacity, replace a failing vehicle or occupy a spare role. Spare spacecraft, deorbiting units and test articles should not be silently counted as equivalent serving nodes. Comparisons need matched dates and definitions, with conflicting sources explained rather than averaged. [@SX; @S47; @ESAENV]

Constellation continuity involves manufacturing, launch, orbit raising, commissioning, ground deployment and user integration. Cross-generation compatibility and software can govern when new hardware becomes useful. Chapter 20 develops that lifecycle. Orbital congestion, conjunction coordination, spectrum coordination and disposal also scale with the architecture; a high replenishment rate creates continuing obligations as well as opportunities for technical refresh. [@S2; @ESAENV; @ITU]

## Summary

Constellations organize spacecraft around a delivered capability. Broadband, mobile access, navigation, observation, weather and military networks need different geometries and operating arrangements. Identify the mission, operator, orbit design, payload and ground/user system, then interpret fleet figures by date and counting basis. The meaningful comparison is coverage, capacity, information or continuity available to users, supported by an architecture that can be operated and replenished over time.
