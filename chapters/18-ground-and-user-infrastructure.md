# Chapter 18. Ground and user infrastructure

## Overview

A satellite becomes a useful service through infrastructure on Earth: antennas reach the spacecraft, control systems manage it, processing turns measurements into products, networks deliver traffic, and terminals connect users. These functions can belong to different organizations. A ground-station company may supply antenna time while the spacecraft operator retains command authority; a cloud provider may process data without operating the satellite; a terminal manufacturer may supply equipment that still requires a network subscription and authorization.

This chapter surveys those roles and the principal public networks, commercial providers, software families and user equipment. It covers near-Earth missions, communications networks and deep-space links, then follows data to its users. Its focus is the operating and industrial map rather than antenna design. Earlier mission chapters remain the primary home for individual service inventories and payload specifications. [@DSN; @NSNGROUND; @KSAT; @HUG]

## 18.1 The ground segment and service chain {#ground-service-map}

The ground segment includes much more than a radio dish. Telemetry, tracking and command (TT&C) connects health information, orbit-related measurements and authorized instructions. A mission control system manages spacecraft activity; a payload ground system processes observations or communications traffic. Gateways connect satellite networks to terrestrial networks. User terminals are the equipment at the service endpoint. These functions can share a site while retaining separate access controls and responsibilities. [@SCANGROUND; @CCSDSPUB]

The map below identifies the main purchases and the party responsible for the mission. A complete commercial offer can combine several rows.

| Function | Major examples | What reaches the customer |
|---|---|---|
| Spacecraft command and monitoring | NASA/JPL, ESA operations, national and commercial control centers | Authorized execution of mission plans and assessment of spacecraft health |
| Direct-to-Earth access | KSAT, SSC Space, Viasat Real-Time Earth, Leaf Space and ATLAS Space Operations | Scheduled or managed contacts, downlinked data and supported command paths |
| Relay | NASA's TDRS architecture, European Data Relay System | Additional connectivity beyond a spacecraft's immediate ground visibility |
| Deep-space links | NASA Deep Space Network, ESA Estrack | Sensitive reception, navigation measurements and command capability |
| Network gateways and hubs | Satellite operators, Hughes and iDirect products | Connection to terrestrial traffic and management of user access |
| Mission software and processing | GMV, Kratos, agency systems and cloud services | Control, scheduling, processing, distribution and operational tools |
| User access | Fixed, maritime, aviation, land-mobile and handheld equipment | A usable service within supported coverage and authorization |

Ownership, operational control and data rights are different questions. Purchasing antenna time does not automatically outsource command decisions, provide every frequency band or authorize transmission in every country. The interface and service agreement define where a provider's responsibility ends and the customer's begins. [@KSAT; @SSCSPACE; @ITU]

## 18.2 NASA's near-Earth and deep-space networks {#ground-nasa}

NASA's Space Communications and Navigation (SCaN) program connects agency missions to communications and navigation infrastructure. The Near Space Network supports missions through a combination of direct-to-Earth facilities, relay arrangements and commercial services. Its significance is a managed network resource: a mission acquires compatible support, scheduling, interfaces and delivery arrangements rather than treating any available antenna as interchangeable. [@SCANGROUND; @NSNGROUND]

The Tracking and Data Relay Satellite System (TDRSS) established a major relay architecture for low Earth orbit, including crewed and scientific users. Its Tracking and Data Relay Satellites (TDRS) extend opportunities for contact beyond short direct passes. Ground facilities, compatible spacecraft terminals and network scheduling remain necessary. NASA's transition toward commercial relay capabilities should be followed through accepted services and mission agreements; it does not make every proposed commercial relay a current substitute for every legacy function. [@TDRS; @NSNGROUND]

The Deep Space Network (DSN), operated for NASA by the Jet Propulsion Laboratory, serves planetary and other distant missions. Its complexes near Goldstone in California, Madrid in Spain and Canberra in Australia are separated around Earth to sustain access as the planet rotates. The recognizable infrastructure includes approximately 70-metre and 34-metre antennas, supporting spacecraft links and radiometric navigation measurements. Frequency support and available performance depend on the antenna and configuration. [@DSN; @DSNBANDS]

The DSN's strategic value is shared infrastructure for missions that could not each justify an independent global deep-space network. Large antennas, sensitive receivers and navigation support are scarce resources, so mission schedules compete for access. A probe's instrument data rate and its distance do not by themselves establish how quickly all recorded observations will arrive on Earth. Stored data, contact allocations and ground processing complete that delivery chain. [@DSN; @DTN]

## 18.3 European and other public networks {#ground-international}

The European Space Agency (ESA) operates Estrack and mission-control infrastructure associated with the European Space Operations Centre (ESOC) in Darmstadt. Estrack's major deep-space stations at New Norcia in Australia, Cebreros in Spain and Malargüe in Argentina include 35-metre-class antennas. These sites provide European mission access and support cooperation with partner networks. Common standards assist cross-support, while actual support requires compatible equipment and an operating agreement. [@ESTRACK; @ESOC]

The European Data Relay System (EDRS), also called SpaceDataHighway, uses relay infrastructure and laser terminals to connect Earth-observation users with ground delivery. Airbus's service role, TESAT's optical-terminal technology and the observation mission's responsibilities are distinct parts of the architecture. An optical link between spacecraft avoids cloud blockage along that path; optical ground access has different atmospheric constraints. [@EDRS; @TESAT]

India's ISRO Telemetry, Tracking and Command Network (ISTRAC) and Indian Deep Space Network support national missions from Earth orbit to planetary exploration. Japan's JAXA maintains tracking and deep-space facilities including Usuda and Misasa. China's ground infrastructure supports national science, navigation, human spaceflight and exploration, with Tianlian relay spacecraft and deep-space facilities performing different functions. Their public roles can be identified without inferring detailed military command authority from a facility's name. [@ISTRAC; @JAXAGROUND; @S30; @TDRSCN]

China's Beijing Aerospace Control Center and Xi'an Satellite Control Center are important names in mission-control and tracking accounts. Beijing is closely associated with crewed-flight and exploration operations, while Xi'an appears in satellite-control and tracking support. Tianlian provides relay access within the wider architecture; a relay spacecraft, control center and payload-data system perform different jobs. Public program releases identify the relevant participants for a particular mission. [@CMSA; @S30]

National networks also connect spacecraft operations to payload processing and user agencies. Weather and navigation systems have ground-control and service-monitoring infrastructures designed around continuity and integrity, not merely downloading an occasional image. Interagency cooperation can share observations or antenna resources without transferring ownership of the spacecraft. [@GOES; @GPSMOD; @S47]

## 18.4 Commercial ground networks {#ground-commercial}

Kongsberg Satellite Services (KSAT), based in Norway, is a major provider of ground-station access and mission services. Its Svalbard infrastructure is particularly valuable for polar-orbiting spacecraft because passes converge at high latitudes. A mission's inclination, local visibility, frequency support and required delivery time determine whether that geographic advantage meets its needs. KSAT's network model combines stations and service management rather than selling every customer a dedicated dish. [@KSAT]

SSC Space, historically associated with the Swedish Space Corporation name, supplies ground-network and mission services. Its Swedish facilities and international network connect a national space heritage to commercial customers. The short form SSC has another meaning in U.S. military space, Space Systems Command; the full organization and role should accompany it when ambiguity matters. [@SSCSPACE]

Viasat Real-Time Earth supplies ground services for operators needing scheduled communications and data delivery. It is a different business function from buying broadband capacity through a Viasat satellite. Leaf Space and ATLAS Space Operations also offer managed ground access, with software coordinating contacts and delivery across infrastructure. These providers differ in stations, bands, supported missions, integration and service scope; a global site map is not a guarantee that every customer can use every antenna. [@RTE; @LEAF; @ATLASGROUND]

A ground-service agreement should be understood through the delivered function: contact scheduling, command uplink, raw or processed data, network transport, operational support and contingency access. Availability, latency and recovery arrangements can matter more than the total number of sites. This distinction explains why operators sometimes combine their own stations, national networks and commercial access. [@KSAT; @SSCSPACE; @LEAF]

## 18.5 Cloud services and mission software {#ground-software-cloud}

Cloud-connected ground services place antenna scheduling, data transport and processing close to scalable computing. Amazon Web Services (AWS) Ground Station is a recognizable offering in this category; Microsoft's Azure Orbital initiatives connect another cloud ecosystem to ground infrastructure and partners. The useful distinction is between antenna access, cloud infrastructure and the customer's mission applications. Product availability, regions and supported configurations require a dated service record rather than an assumption that every announced capability remains available. [@AWSGROUND; @AZUREORBITAL]

Kratos's OpenSpace platform emphasizes software-defined and virtualized ground functions. GMV supplies mission-control and flight-dynamics software, including its hifly and focus product families. These vendors can support operator-owned infrastructure or managed services. Moving functions into software can make deployment and scaling easier, but does not eliminate radio hardware, time synchronization, secure access or verification of the complete chain. [@KRATOSGROUND; @GMVGROUND]

ESA's Spacecraft Control and Operations System-2000 (SCOS-2000) is a prominent control-system heritage. The European Ground Systems Common Core (EGS-CC) addresses reusable ground-system infrastructure through a European institutional and industrial effort. NASA/JPL's Advanced Multi-Mission Operations System (AMMOS) supplies reusable operations capabilities for multiple missions, while NASA's Open Mission Control Technologies (Open MCT) provides visualization infrastructure. A reusable software framework and an operated, mission-accepted control center are different deliverables. [@SCOS; @EGSCC; @AMMOS; @OPENMCT]

Software manages telemetry interpretation, command preparation, event planning, orbit determination, contact scheduling and anomaly response. Interfaces and configuration records keep these functions aligned with the spacecraft. Chapter 13 surveys the standards; Chapter 20 follows the operational lifecycle and the people accountable for decisions.

## 18.6 Gateways, hubs and user terminals {#ground-user-terminals}

A user terminal must match the network's frequency, waveform, antenna geometry and access rules. A fixed GEO terminal points toward a nearly stationary position; a moving-platform or non-geostationary service needs tracking and handover capability. Low Earth orbit (LEO) broadband terminals commonly use electronically steered arrays, while other services use mechanically steered antennas or handheld equipment. Orbit alone does not determine terminal size or user throughput. [@SX; @EUT; @IR; @ESABANDS]

Hughes's JUPITER ground platform and ST Engineering iDirect products illustrate hub and modem infrastructure for satellite networks. Their role is different from operating every satellite whose traffic passes through the equipment. Gilat's SkyEdge family supplies another recognized ground-platform lineage. Network design, licensing, supported modem modes and operator acceptance govern which equipment can be used together. [@HUG; @IDIRECT; @GILAT]

Intellian supplies antennas and terminals across maritime and other markets; Kymeta develops electronically steered flat-panel terminals; ThinKom is associated with aviation and other mobile antennas. These firms serve operator and platform integrations rather than automatically providing the subscription themselves. An approved maritime or aviation installation also needs the relevant platform integration and operating permissions. [@INTELLIAN; @KYMETA; @THINKOM]

Military terminals add access management, protected waveforms and integration with command networks. Wideband Global SATCOM, the Mobile User Objective System and Advanced Extremely High Frequency support different terminal communities. A commercial multiorbit antenna does not make all protected government services available to its owner. Likewise, a direct-to-device announcement must identify compatible phones, service areas, spectrum and supported functions rather than imply universal ordinary-handset broadband. [@WGS; @MUOS; @AEHF; @CELL; @AST]

## 18.7 Data distribution, rights and useful access {#ground-data-access}

Data access can be an archive search, a live feed, an application interface or a finished information product. NASA Earthdata, the U.S. Geological Survey's EarthExplorer and the Copernicus Data Space Ecosystem provide recognizable entry points for public observations. NOAA's data-distribution programs support another operational user community. A public archive and a commercial analytics subscription can use related measurements while providing different processing, timeliness and rights. [@EARTHDATA; @EARTHEXPLORER; @CDSE; @NOAADATA]

The complete access description includes observation time, processing level, geolocation, delivery latency, coverage and permitted use. Cloud processing can reduce the need to download entire archives, while fees and access terms may still apply to computation or specialized products. For communications customers, the equivalent chain includes terminal authorization, subscribed capacity, terrestrial routing and service support. In both cases, a visible spacecraft is only one component of the usable service.

## Summary

Ground and user infrastructure connects spacecraft to decisions and customers. Public networks, commercial antenna services, mission software, cloud processing, gateways and terminals perform different roles. Recognize who commands the spacecraft, who transports or processes the information and who authorizes user access. The most useful comparison follows the full service chain, including compatibility, geography, delivery and continuity, rather than counting antennas or assuming a network subscription supplies every required function.
