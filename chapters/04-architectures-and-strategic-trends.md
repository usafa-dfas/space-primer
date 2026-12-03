# Chapter 4. Architectures and strategic trends

## Overview

A space architecture is the arrangement of spacecraft, payloads, links, ground facilities, user equipment and operating relationships that delivers a capability. Orbit is one part of that arrangement. A satellite network also depends on how information moves, who can obtain service, how the fleet is replenished and what happens when an element becomes unavailable. Architecture therefore connects the physical system to the institution and the user.

Several changes define the current landscape: proliferated constellations, combinations of orbital regimes, optical and radio networking, commercial service integration, distributed sensing, more adaptable payloads and infrastructure extending into cislunar space. These trends coexist with enduring GEO communications, MEO navigation and specialized scientific missions. This chapter surveys the principal architecture families and explains the operational, industrial and strategic consequences of each.

## 4.1 Architecture families and their principal uses {#orbital-architecture-families}

Architecture choice begins with the service. Broadband, navigation, missile warning, weather observation and astronomy impose different coverage, capacity, timing and access requirements. The comparison below describes the main families; their geometry and representative altitudes are developed in the [orbit reference](../appendices/orbits.md#orbit-reference). [@ESAORB; @S6; @GPSORB]

| Architecture family | Major examples | Principal advantage and dependence |
|---|---|---|
| Proliferated LEO communications | Starlink, OneWeb, Qianfan and developing broadband networks | Many relatively close links and recurring capacity growth; depends on coordinated fleet operations, terminals, gateways and replenishment. |
| Distributed LEO sensing and transport | PWSA, commercial imaging and radar constellations | More observing opportunities and distributed nodes; depends on data movement, processing and integration into users’ decisions. |
| MEO navigation | GPS, Galileo, GLONASS and BeiDou’s MEO component | Broad visibility from multiple spacecraft; depends on precise timing, control and compatible receivers. |
| MEO broadband | O3b mPOWER | Larger footprints than lower-orbit systems with shorter propagation paths than GEO; depends on tracking terminals and managed network integration. |
| GEO regional infrastructure | WGS, ViaSat-3, GOES, Meteosat and commercial communications fleets | Persistent regional coverage and stable ground pointing; less favorable geometry at high latitudes. |
| Highly elliptical and inclined regional systems | ASBM, QZSS and parts of BeiDou | Geometry tailored to northern or regional users; performance varies through the orbital cycle and across the service region. |
| Lunar and deep-space infrastructure | Queqiao relays, planned Moonlight and Lunar Pathfinder, Deep Space Network | Access to distant missions and obscured regions; depends on interoperable communications, navigation, ground support and service agreements. |

No family is universally superior. A GEO weather spacecraft is valuable because it repeatedly sees the same region; a polar weather or imaging mission is valuable because Earth rotates beneath its ground track. A broadband constellation seeks connectivity opportunities, while a navigation constellation must provide usable geometric and timing references. Architectural comparison should therefore begin with the outcome to be delivered, not a ranking of orbital altitude. [@GOES; @LAND; @GPSORB]

## 4.2 Proliferation, replenishment and distributed capability {#what-proliferates-in-a-proliferated-architecture}

Proliferation distributes capability across a larger number of nodes. In communications, this can create many simultaneous links and permit capacity to expand through repeated launches. In sensing, it can increase observation opportunities and reduce dependence on a few spacecraft. The significance is not the count alone: the nodes must have the coverage, payloads, connections and operating support needed to deliver a useful service. [@S6; @EUT; @SX]

Starlink’s architecture connects spacecraft manufacturing, launch, terminals and service operations within one company. OneWeb combines a LEO fleet with a distribution model oriented toward institutional customers and partners. China’s Qianfan and Guowang initiatives add major state and commercially organized deployment efforts. Their comparative importance depends on deployed capacity, geographic authorization, customer equipment and service availability as well as design constellation size. [@SX; @EUT; @SATNET; @QF]

The Proliferated Warfighter Space Architecture (PWSA) applies distributed capability to military transport and tracking. Its Transport Layer moves data, while its Tracking Layer supports missile-warning and tracking functions. Successive tranches introduce new spacecraft and capabilities through multiple suppliers. This structure seeks recurring delivery and technological refresh, but it also requires interoperability among vendors, generations, ground systems and operational users. [@S6; @SDA; @S12]

Proliferation can reduce the consequence of losing a particular spacecraft, but it creates its own demands. Larger fleets require orbit determination, conjunction assessment, software configuration, replenishment and disposal at scale. Common components or software can create shared failure modes even when spacecraft are physically distributed. A resilient constellation therefore needs diversity and recovery arrangements appropriate to its mission rather than simply a high satellite count. [@S2; @ESAENV; @S49]

## 4.3 Multi-orbit networks and hybrid ownership {#multi-orbit-networks-and-hybrid-ownership}

A multi-orbit architecture combines different orbital geometries. A hybrid architecture combines capabilities supplied by different owners or institutional sectors. These ideas often appear together but are not synonymous: one company can own several orbital fleets, and several owners can contribute capacity from the same orbit regime. [@EUT; @S49]

Eutelsat combines GEO infrastructure with OneWeb’s LEO network. SES combines a large geostationary portfolio with O3b mPOWER in MEO. Viasat’s Inmarsat NexusWave service combines connections from multiple networks for maritime users. The practical value is the ability to match links to location, traffic and availability requirements. The customer’s experience depends on the terminal, routing, network management and contracted service rather than on the portfolio diagram alone. [@EUT; @S26; @SES; @NEX]

Navigation provides a different form of layering. BeiDou combines MEO, GEO and inclined geosynchronous spacecraft. Regional navigation and SBAS services augment global constellations, while LEO PNT demonstrations and commercial offerings seek additional signal strength, geometry and continuity. These layers are useful only when receivers and service definitions support them. More visible satellites do not automatically provide certified integrity, authenticated ranging or seamless operation for every user. [@BDSORB; @NAVSURV35; @NAVSURV39; @NAVSURV45]

Government-commercial integration adds institutional diversity. The Space Force’s Commercial Space Strategy and its Commercial Augmentation Space Reserve concept address access to commercial capability, including during a crisis. Such arrangements can broaden available capacity and accelerate service access. They also make contracts, security arrangements, priority rules, terminal compatibility and continuity planning part of the architecture. [@S49; @S50]

## 4.4 The network between spacecraft and users {#architecture-network}

Communications architecture includes feeder links, user links, crosslinks and terrestrial connections. A feeder link connects the spacecraft network to a gateway or larger network. A user link connects the service to a terminal. Crosslinks connect spacecraft to one another. These functions may use different frequencies or optical carriers, with different antennas and operating requirements. [@HUG; @TDRS; @EDRS]

Optical crosslinks can move data between spacecraft without an immediate ground contact. The European Data Relay System demonstrates an architecture in which Earth-observation spacecraft send information through relay satellites rather than waiting for the next direct pass over a receiving station. Crosslinks can reduce dependence on a particular gateway location, but they do not eliminate the need for ground access, processing or service control. [@EDRS]

The ground segment contains more than tracking antennas. Mission-control facilities operate spacecraft; gateways connect traffic; data-processing centers turn measurements into products; authentication and service-management systems control access; and users need equipment that can employ the result. For navigation, control-segment modernization and receiver deployment can determine when a spacecraft’s new signals become useful. For communications, terminal capability and gateway availability can determine where an otherwise functioning network can serve customers. [@GPSMOD; @NAVSURV07; @HUG; @AMZPRE]

| Network element | Principal contribution | Representative dependency |
|---|---|---|
| User terminal or receiver | Converts the space service into an application | Compatible waveform, antenna, software, power and service authorization. |
| Gateway or relay | Moves traffic between network domains | Visibility, capacity, spectrum and terrestrial connections. |
| Mission control | Maintains spacecraft configuration and operation | Command links, personnel, software and orbital information. |
| Processing and distribution | Produces usable information | Calibration, latency, data formats, archives and user access. |
| Crosslinks | Connect distributed spacecraft | Compatible terminals, routing and network management. |

## 4.5 Disaggregation, hosted payloads and adaptable spacecraft {#architecture-payloads}

Disaggregation separates functions that might otherwise share one platform or program. A dedicated payload can fly on a separate spacecraft, a mission can be divided among several layers, or a government instrument can be hosted on a commercial or partner platform. The benefit may be faster access, independent modernization or a different allocation of cost and risk. The resulting interfaces and service dependencies must still be managed. [@S6; @EPS; @S22]

The Arctic Satellite Broadband Mission (ASBM) is a clear hosted-payload example. Space Norway’s spacecraft carry payloads for different customers, including U.S. Enhanced Polar System–Recapitalization capability. The host provides orbit and spacecraft support, while the payload sponsor has its own mission and acceptance requirements. This arrangement obtains high-latitude infrastructure through partnership rather than requiring each participant to supply a complete independent constellation. [@EPS; @ASBMORB]

Reconfigurable payloads change another part of the architecture. Communications spacecraft can allocate capacity through digital processing and steerable beams, while navigation experiments investigate updated signals and message formats. O3b mPOWER’s service model emphasizes managed capacity; NTS-3 explores reprogrammable PNT functions; Galileo modernization includes more adaptable spacecraft capabilities. Reconfiguration can extend useful life and respond to changing requirements, but it remains bounded by the hardware, power, thermal capacity, spectrum and user equipment actually available. [@SES; @BOE; @NAVSURV48; @NAVSURV02]

Common spacecraft platforms and hosted-payload products can also lower integration barriers. They let a customer concentrate on the mission payload while relying on a supplier’s established infrastructure. This can broaden access for smaller missions, but the payload inherits accommodation, orbit, communications and schedule constraints from its host or platform. [@S22; @S23]

## 4.6 Responsive capacity and industrial readiness {#responsive-to-which-request}

Responsiveness concerns the time between a user’s need and delivery of useful capability. Several different processes contribute: reallocating existing capacity, changing software or tasking, purchasing a commercial service, launching replacement hardware, or developing a new system. A rapid launch is valuable only if an appropriate spacecraft, launch site, ground system and user connection are ready. [@S49; @NSSL]

Recurring constellation deployment can create industrial readiness through established designs, production lines and launch arrangements. It can also create demand for continuous funding and replenishment. SDA’s tranches and commercial broadband fleet expansion both depend on a pipeline of hardware and services rather than a single successful demonstration. Suppliers must sustain quality and integration across repeated deliveries, while operators absorb the new capacity without disrupting existing service. [@SDA; @EUT; @SESQ]

Service procurement can meet some needs sooner than new spacecraft acquisition. Governments can acquire imagery, bandwidth or launch from existing suppliers while developing specialized sovereign capabilities in parallel. The time advantage depends on whether the commercial service actually meets the user’s coverage, latency, security and access requirements. Procurement flexibility does not remove the need for technical and operational integration. [@S49; @S50; @NGA]

## 4.7 Cislunar infrastructure and access {#who-can-use-a-lunar-relay}

Cislunar architectures extend the familiar need for transport, communications, navigation and ground support into a region with different distances and visibility. A mission on the lunar far side cannot maintain a direct Earth radio link without suitable relay geometry. Surface users need local coverage and timing references, while orbiters and landers must connect with Earth-based operations and data systems. These requirements make infrastructure choices central to the missions that can be supported. [@LUNAR; @S34; @DSN]

China’s Queqiao-2 supported Chang’e-6’s far-side operations. ESA’s Lunar Pathfinder is a developing relay, and Moonlight addresses a broader communications and navigation service architecture. NASA’s lunar relay procurement seeks commercial services through its network framework. LunaNet defines interoperability across participating services rather than naming one constellation. Together these efforts illustrate several institutional models for supplying similar enabling functions. [@LUNAR; @S37; @S38; @NAVSURV57; @NAVSURV59]

Navigation has its own layered development path. Earth GNSS reception at lunar distance has been demonstrated by LuGRE, while dedicated lunar navigation concepts seek more dependable regional coverage. Surface reference stations, common lunar time and compatible signals are part of the wider system. A successful receiver demonstration establishes an important capability, but it does not remove the need for a service architecture with defined coverage and performance. [@NAVSURV65; @NAVSURV56; @NAVSURV62]

The Deep Space Network supplies the Earth end of communications and tracking for many distant missions. Its complexes near Goldstone, Madrid and Canberra provide geographically distributed support as Earth rotates. Space relays and ground networks therefore complement one another; extending activity beyond Earth orbit increases the importance of scheduling, shared access and interoperability across the complete chain. [@DSN]

## 4.8 Strategic implications and continuing constraints {#architecture-strategy}

Architecture changes redistribute dependence. A government that integrates commercial services may gain capacity and innovation while depending on a provider’s financial health, network and contractual commitments. A proliferated constellation may distribute spacecraft risk while relying on shared software and production. A multi-orbit service may improve availability while requiring more complex terminals and network management. These tradeoffs should be assessed against the mission rather than treated as automatic benefits or defects. [@S49; @EUT; @S6]

Spectrum coordination, orbital congestion and disposal requirements also constrain expansion. Large fleets share the orbital environment with other operators and with debris. A network’s business and operational model must account for collision avoidance, replenishment and end-of-life behavior, not only initial deployment. International coordination is consequently part of infrastructure growth rather than an external administrative detail. [@S2; @ESAENV; @ITU]

## Summary

The central architecture trends are proliferation, multi-orbit integration, commercial and allied participation, distributed networking, adaptable payloads and expansion toward the Moon. Each changes how capability is produced, accessed and sustained. Their value depends on the links among spacecraft, ground systems, institutions and users.

The enduring comparison is between complete service architectures. Satellite count, orbit and payload capability are important specifications, but they do not by themselves establish resilience, responsiveness or customer availability. The most useful architectural description identifies the mission, major nodes, connections, ownership and recovery arrangements, then explains how those elements work together.
