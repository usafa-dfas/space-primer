# Orbits and operating regions {#orbit-reference}

## Overview

Orbit selection organizes much of the space enterprise. Communications operators need useful coverage and reachable terminals; navigation operators need several well-separated signals in a receiver’s sky; imaging missions need predictable views of Earth; astronomers need access to targets with manageable thermal and background conditions. Altitude helps explain these choices, but does not describe an architecture by itself. The central body, inclination, shape, orientation, constellation arrangement and ground network also matter. [@ESAORB; @NASABSF]

This appendix surveys the principal operating regions and the systems that make them significant. It separates altitude classes from geometric properties: a satellite can simultaneously occupy low Earth orbit, a near-polar plane and a Sun-synchronous trajectory. Cislunar space contains several families rather than one altitude band. Heights below are approximate distances above the relevant surface unless explicitly identified as distances from a body's center. They describe representative mission configurations, not current tracking solutions.

| Operating region or geometry | Characteristic scale | Principal operational value |
|---|---|---|
| Low Earth orbit | Up to roughly 2,000 km altitude | Proximity for imaging, mobile communications, broadband, laboratories and distributed sensing |
| Medium Earth orbit | Between LEO and geosynchronous altitude | Broad footprints for global navigation and specialized broadband |
| Geostationary orbit | About 35,786 km above the equator | Persistent regional visibility with nearly fixed ground pointing |
| Highly elliptical Earth orbit | Widely separated perigee and apogee; no single altitude range | Long dwell over selected regions or extended scientific observations |
| Lunar and cislunar families | Specified relative to Earth, the Moon or the Earth–Moon system | Surface access, mapping, relay, navigation and staging |
| Sun–Earth libration regions and solar orbits | Distances measured relative to Earth or the Sun | Solar monitoring, stable astronomical observing and planetary exploration |

The examples below show why different missions share a region and why apparently similar orbit labels can imply different services. Operational performance still depends on payloads, ground access and user equipment. [@ESAORB; @NASALAGR]

## Reading an orbit description {#orbit-elements}

An orbit description should first name the **central body** and the reference for its distances. A 400 km Earth orbit and a 400 km lunar orbit have very different periods and environmental conditions. For an ellipse, **perigee** and **apogee** are the closest and farthest points from Earth; **perilune** and **apolune** are the corresponding lunar terms. A quoted “orbit of 500 by 40,000 km” usually gives the two altitudes, whereas a semimajor axis is measured from the central body's center. [@NASABSF]

The classical orbital elements describe size through semimajor axis, shape through eccentricity, plane tilt through inclination, and orientation through the right ascension of the ascending node and argument of periapsis. A position along the orbit and an epoch make that description time-specific. Exchanged trajectories also need declared frames and time systems; CCSDS Orbit Ephemeris Messages provide one standardized representation discussed in Chapter 13. [@CCSDSPUB]

These elements are useful identifiers rather than a substitute for a mission description: two spacecraft can have similar altitudes but different access to a target because their planes and positions differ. [@NASABSF]

For a reader comparing programs, four additional distinctions are particularly useful:

- **Period** is the time to complete an orbit. It is not the interval between useful observations of a target.
- **Revisit** concerns opportunities to observe a location; **ground-track repeat** concerns recurrence of the orbital track. Off-nadir viewing and additional spacecraft can shorten revisit without changing the repeat cycle.
- **Coverage** depends on the field of view, elevation limits and number of spacecraft. Seeing a satellite above the horizon does not establish authorized service or usable capacity.
- **Local solar time** at the equator crossing helps describe illumination for Sun-synchronous imaging. It differs from the longitude of a geostationary satellite's nominal station. [@ESAORB; @LAND; @SENTORB]

A constellation is an arrangement of multiple spacecraft, often across several planes or shells. A shell describes a group with related altitude and inclination; it is not a separate orbit class. Continuous broadband, simultaneous navigation ranging and daily imaging impose different requirements on the arrangement. Design inventory, spacecraft launched and spacecraft available for service must therefore remain separate quantities. [@GPSORB; @ONEWEBORB; @SX]

## Low Earth orbit and very low Earth orbit {#orbit-leo}

**Low Earth orbit (LEO)** generally extends to about 2,000 km. Most familiar operating missions fly hundreds of kilometres above Earth, with periods of roughly an hour and a half to two hours across much of that range. Proximity supports strong links, useful spatial resolution and access by crew and cargo vehicles. Each spacecraft sees only part of Earth at a time and moves rapidly relative to a ground user. Continuous communications consequently requires coordinated handovers, multiple orbital planes and a ground or crosslink network. [@ESAORB]

**Very low Earth orbit (VLEO)** is a less standardized label for the lower portion of LEO, often below roughly 450 km. It describes a trade space rather than a universally agreed boundary. Lower altitude can improve a sensor's view and shorten a communications path, but atmospheric drag increases demands on propulsion, lifetime and replenishment. Solar activity changes the upper atmosphere, so altitude alone cannot establish a reliable remaining lifetime. [@ESAENV]

LEO accommodates several distinct industries. The International Space Station and Tiangong use accessible orbits near 400 km for sustained human activity. The ISS's approximately 51.6° inclination and Tiangong's roughly 41.5° inclination produce different ground coverage and launch-access requirements, although both stations operate near 400 km. Neither passes over the poles. Chapter 27 relates these geometries to crew access, logistics and station operations. Broadband systems use many moving spacecraft to deliver a persistent service: Starlink operates multiple shells at several hundred kilometres, while OneWeb's first generation uses near-polar planes around 1,200 km. Iridium uses a roughly 780 km near-polar constellation for mobile voice, data and related services. These are different designs responding to different terminal, coverage and capacity requirements. Their production models also differ: SpaceX integrates manufacture, launch and network operation, while OneWeb procures through an industrial supply chain. Chapter 10 maps these manufacturer/operator relationships. [@ONEWEBMAKE] [@ISS; @CMSA; @TIANGONGARCH; @SX; @EUT; @ONEWEBORB; @IRORBIT]

The same region supports Landsat, Copernicus, NISAR and commercial imaging fleets; distributed transport and tracking in the Proliferated Warfighter Space Architecture, whose Tranche 1 satellites target about 1,000 km; and proposed complementary navigation services such as Xona's Pulsar. A LEO navigation proposal has shorter propagation distances than traditional medium-altitude navigation, but must establish its own timing, ephemeris, coverage and receiver ecosystem. Being in LEO does not by itself make a signal available to a conventional navigation receiver. [@LAND; @COPERNICUS; @S46; @S6; @SDAT1L1; @NAVSURV42]

## Polar, Sun-synchronous and repeat-ground-track orbits {#orbit-sso}

A **polar orbit** has inclination near 90°, allowing high-latitude access as Earth rotates beneath successive passes. A **Sun-synchronous orbit (SSO)** has a precessing plane that maintains approximately the same local solar time at its equator crossings. Familiar Earth-observation examples are usually retrograde, near-polar LEO missions, often around 600–850 km and 97–99° inclination. Those are representative configurations, not the definition of Sun synchronism. [@ESAORB]

Consistent illumination makes measurements from different dates easier to compare. It is especially valuable for optical land imaging, while predictable sampling and thermal conditions also benefit radar and weather missions. A morning or afternoon crossing can be chosen for a particular observation need; a dawn–dusk geometry offers another illumination environment. Sun synchronism does not guarantee a cloud-free view, continuous sunlight or continuous observation of a target. [@ESAORB; @LAND]

| System | Representative geometry | What the geometry enables |
|---|---|---|
| Landsat 9 | About 705 km; 16-day repeat | Comparable land observations for a long environmental record |
| NISAR | About 747 km; 12-day repeat | Repeated radar measurements of deformation, vegetation and ice |
| Sentinel-1 | About 693 km, near-polar Sun-synchronous | Systematic radar coverage through clouds and without solar illumination |
| Sentinel-2 | About 786 km, Sun-synchronous | Wide-area multispectral land observation |
| Joint Polar Satellite System and Metop | Polar weather-orbit families | Global atmospheric sampling that complements geostationary weather imagery |

These examples illustrate measurement strategies rather than a ranking of orbit quality. A ground-track cycle describes repeat geometry; actual usable sampling depends on spacecraft availability, sensor pointing and the constellation. Weather satellites also supply soundings for forecast models, whereas an imaging mission may emphasize surface change. [@LAND; @S46; @SENTORB; @JPSS; @METOP]

Iridium demonstrates why “polar” should not become shorthand for Sun-synchronous imaging. Its high-latitude reach serves communications users, including maritime and aviation customers. Its mission value comes from network continuity and terminal access rather than repeated solar illumination. National observing families such as ALOS and Resourcesat use polar and Sun-synchronous mission geometries for different land measurements, further illustrating that orbit classification does not identify the sensor. [@ALOS; @ISROEO] [@IR; @IRORBIT]

## Medium Earth orbit {#orbit-meo}

**Medium Earth orbit (MEO)** lies between LEO and geosynchronous altitude, conventionally above about 2,000 km and below about 35,786 km. Global navigation is its most prevalent strategic application. Broad footprints and suitable orbital arrangements allow receivers to see several spacecraft simultaneously; precise clocks, orbit knowledge and ground control turn those signals into position and time. A small number of large footprints is not sufficient by itself: a usable navigation solution needs favorable geometry and dependable signal and timing performance. [@ESAORB; @GNSS]

| System | Approximate operational altitude | Architecture and significance |
|---|---|---|
| Global Positioning System (GPS) | 20,200 km; approximately 12-hour period | U.S. global navigation and timing, organized around a baseline 24-slot constellation geometry |
| GLONASS | 19,100 km | Russian global navigation; inclined planes provide an independently operated signal source |
| Galileo | 23,222 km | European Union civil-governed global navigation and timing |
| BeiDou | MEO component near 21,500 km | Global component of a network that also uses geostationary and inclined geosynchronous spacecraft |
| O3b mPOWER | Near 8,000 km | SES high-throughput communications network serving managed broadband markets |

The navigation entries summarize orbit families, not current healthy-satellite inventories. Chapter 6 distinguishes constellation design, modernization and service status. A receiver can combine multiple systems only when its hardware, software and service permissions support their signals. [@GPSORB; @GNSS; @GALORB; @BDSORB]

O3b mPOWER demonstrates a different MEO niche. Its equatorial geometry and electronically managed capacity serve enterprise, mobility, government and network-backhaul customers. MEO provides a useful bridge between the shorter propagation paths of LEO and the large regional footprints of GEO. It does not offer the same high-latitude geometry as a polar constellation, and users need tracking and handover arrangements rather than a permanently fixed GEO look angle. [@SES; @BOE]

## Geosynchronous and geostationary orbits {#orbit-geo}

A **geosynchronous orbit (GSO)** matches Earth's sidereal rotation period, approximately 23 hours 56 minutes. Its semimajor axis is about 42,164 km from Earth's center. **Geostationary Earth orbit (GEO)** is the circular, equatorial, prograde special case at about 35,786 km altitude. A satellite maintained near its assigned longitude appears nearly fixed in a ground observer's sky. Inclined or eccentric geosynchronous spacecraft instead trace a daily motion relative to that observer. [@ESAORB]

GEO is the foundation of regional broadcast, substantial fixed and mobile communications capacity, persistent weather imagery and parts of strategic missile warning. Stable pointing and a large footprint suit fixed ground antennas and continuous observation of a region. The limitations are equally characteristic: longer signal paths than lower orbits, low elevation angles toward high latitudes, and poor visibility near the poles. Capacity can be concentrated in beams rather than spread uniformly across the visible hemisphere. [@ESAORB; @ESABANDS]

Major communications systems include Wideband Global SATCOM, Advanced Extremely High Frequency, ViaSat-3, and the GEO fleets of SES and Eutelsat. GOES, Meteosat and Himawari use persistent regional views for weather monitoring. The Space Based Infrared System includes geosynchronous missile-warning spacecraft. Common orbit geometry does not imply common sensors, protected access or command authority. [@WGS; @AEHF; @VIA; @SES; @EUT; @GOES; @MTG; @HIMAWARI; @S8]

Inclined geosynchronous orbit (**IGSO**) is particularly important in Asian navigation architectures. BeiDou combines IGSO, GEO and MEO components. Japan's Quasi-Zenith Satellite System uses inclined geosynchronous spacecraft with ground tracks chosen to spend substantial time high over Japan, supplemented by GEO spacecraft. NavIC uses regional geosynchronous geometry to serve India and its surroundings. These designs improve regional availability; they are not simply smaller global MEO constellations. [@BDSORB; @QZSSORB; @NAVIC]

## Highly elliptical orbits {#orbit-heo}

A **highly elliptical orbit (HEO)** has a large separation between its closest and farthest points. A spacecraft moves more slowly near apogee, producing long dwell over a selected hemisphere when the orbit is appropriately oriented. Publications sometimes use HEO to mean *high Earth orbit*, generally above geosynchronous altitude; this primer spells out that separate meaning to avoid conflating shape with height. [@ESAORB; @NASABSF]

Molniya-type orbits typically combine a roughly 12-hour period, inclination near 63.4°, a perigee of a few hundred to about 1,000 km and an apogee near 40,000 km. The historical Soviet/Russian Molniya communications network illustrates their value for northern regions poorly served from GEO. Tundra-type orbits use a roughly one-day period and high eccentricity, usually near the same inclination. Neither name specifies one universal altitude pair or an operational fleet. [@MOLNIYA]

Space Norway's Arctic Satellite Broadband Mission uses a different design: two spacecraft in approximately 8,100–43,500 km orbits, near 63° inclination, with a 16-hour period. Their payloads serve high northern latitudes, including U.S. Enhanced Polar System–Recapitalization and commercial services. The host spacecraft, hosted payloads and service providers remain distinct even though they share the same trajectory. [@ASBMORB; @EPS]

Scientific HEO missions use long observing intervals rather than regional communications dwell. Chandra's elongated Earth orbit enables extended X-ray observations outside much of Earth's obstructing environment. Radiation exposure, eclipses, communications windows and changing Earth distance still shape operations. HEO is therefore a versatile geometry, not a synonym for Arctic connectivity. [@CHANDRA]

## Transfer and disposal orbits {#orbit-transfer}

Launch contracts specify delivery conditions, not just an altitude label. A rideshare injection can leave a payload needing further maneuvering to its operating plane or orbit. Chapter 14 maps those service choices, and Chapter 17 covers onward vehicles. [@F9GUIDE; @OTVION]

A **geostationary transfer orbit (GTO)** is an intermediate trajectory, commonly with a low perigee and an apogee near geostationary altitude. Subsequent propulsion changes orbital energy and, where required, inclination. Supersynchronous transfers raise apogee above GEO; electric-propulsion orbit raising may take an extended period. Chemical and electric propulsion can support different phases of these maneuvers; Chapter 12 surveys the suppliers and flight applications, including SMART-1 and BepiColombo. [@SMART1; @T6]

A launch vehicle's GTO delivery figure describes a transport capability, not the payload's accepted service capacity. [@ESAORB; @S15]

Parking orbits, phasing orbits and transfer trajectories similarly support deployment and rendezvous rather than constituting the final service configuration. A spacecraft reported as “on orbit” may still be moving to its operating plane, checking out instruments or awaiting acceptance. This distinction is especially important when comparing new broadband or navigation constellations with established services. [@ESAORB; @AMZ; @S47]

End-of-life disposal must also be distinguished from productive operation. GEO spacecraft can be raised into a graveyard region above the protected operating belt; LEO missions may lower their orbits to reenter. Natural decay depends on atmosphere, altitude and spacecraft properties. Disposal reduces future interference and collision exposure, but does not erase existing debris or make an abandoned spacecraft harmless. The relevant requirements and disposal evidence belong with each program's status. [@ESAENV]

## Cislunar and lunar orbit families {#orbit-cislunar}

**Cislunar space** is the Earth–Moon operating region, not a fixed altitude class. It includes Earth-centered and Moon-centered orbits and trajectories influenced strongly by both bodies. A useful description identifies its reference frame, surface access, communications geometry and intended mission. A distance “from the Moon” must specify surface altitude or distance from the lunar center. [@NASABSF; @CAPSTONE]

Low lunar orbits favor mapping and close observation. NASA's Lunar Reconnaissance Orbiter established a major mapping record from an initial near-polar orbit around 50 km; its orbit evolved over the mission. Low altitude provides detailed measurements but can limit continuous contact with a particular surface location or Earth. Lunar gravity variations and mission lifetime also matter to orbit maintenance. [@LRO]

Elliptical lunar trajectories can trade close approaches for longer visibility over a region. Queqiao-2 supports China's lunar activities, including Chang'e-6; Lunar Pathfinder is a planned commercial communications relay. Their service value depends on the combination of orbit, antennas, protocols and compatible user equipment. A relay's view of a far-side site is distinct from its ability to communicate with Earth at that moment. [@LUNAR; @S37]

| Family | Representative geometry | Principal mission examples and use |
|---|---|---|
| Low lunar orbit | Tens to a few hundred kilometres above the Moon | LRO and other mapping missions; close surface observation |
| Elliptical lunar orbit | Low and high portions chosen for regional visibility | Queqiao-2 and planned relay architectures; communications and observation |
| Near-rectilinear halo orbit (NRHO) | Gateway's planned family ranges from a few thousand to roughly 70,000 km above the Moon, over about 6.5 days | CAPSTONE demonstration and planned Gateway operations; access, communications and staging |
| Distant retrograde orbit (DRO) | Distant lunar-region trajectory, retrograde in the Earth–Moon rotating frame | Artemis I test environment; different access and stability characteristics from NRHO |

NRHO and DRO are three-body orbit families rather than ordinary circular Moon-centered altitude shells. Gateway remains a planned facility in this edition; CAPSTONE demonstrates relevant navigation and operations. Artemis I's use of a DRO demonstrated an exploration trajectory, not the establishment of a permanent service network. [@CAPSTONE; @GATEWAYORB; @ARTEMISIORB]

Lunar communications and navigation proposals, including Moonlight and the Lunar Communications Relay and Navigation Systems effort, add an infrastructure perspective. Their orbit choices must support users at particular landing regions, surface routes and trajectories. Earth navigation signals can sometimes be received at lunar distance, as LuGRE demonstrated, but that result does not establish continuous, globally available lunar coverage. [@S34; @S38; @NAVSURV65]

## Libration-point and heliocentric trajectories {#orbit-lagrange}

**Lagrange points**, also called libration points, are balance locations in an idealized rotating two-body model. Real missions generally follow halo or Lissajous trajectories around a region rather than remaining motionless at a point. The Sun–Earth and Earth–Moon systems have different sets of points; an unqualified “L2” is consequently incomplete. [@NASALAGR]

Sun–Earth L1 and L2 lie about 1.5 million km from Earth, respectively toward and away from the Sun. The Solar and Heliospheric Observatory uses the L1 region for sustained solar observation. The James Webb Space Telescope and Euclid use the L2 region for astronomical observing conditions and manageable thermal geometry. These locations do not remove the need for stationkeeping, communications planning or limits on pointing. [@SOHO; @WEBBM; @EUCLID]

A **heliocentric orbit** is centered on the Sun. Parker Solar Probe uses a highly elliptical solar trajectory for close encounters; Solar Orbiter combines solar observation with an evolving viewing geometry. Planetary cruise missions also travel on solar trajectories between encounters. LISA's planned three-spacecraft formation is heliocentric, illustrating that a space observatory need not use Earth orbit or the Sun–Earth L2 region. A gravity assist changes the trajectory relative to the Sun by exchanging momentum with a planet; it does not make every encounter an orbital capture. [@PARKER; @SOLARORBITER; @NASABSF; @LISA]

Once captured, a mission may be described by the target body's orbit: Juno's Jupiter-centered architecture and Mars Express at Mars illustrate planetary observation, while New Horizons exemplifies flyby access. Europa Clipper is designed to orbit Jupiter while repeatedly encountering Europa; Juice combines Jupiter-system encounters with a planned final Ganymede orbit. A close moon flyby is different from insertion into orbit around that moon. Chapter 28 connects those geometries to scientific objectives. [@JUNO; @MARSEXPRESS; @NEWHORIZONS; @CLIPPER; @JUICE]

## Launch performance and mission phase {#orbit-launch-delivery}

Launcher performance must specify altitude, inclination, departure energy and recovery assumptions. Falcon 9 and Falcon Heavy advertise maximum expendable LEO figures that are different reference cases from recovered-stage missions or high-energy departures. New Glenn’s advertised LEO capacity and SLS’s translunar payload class describe different missions. Chapter 15 connects these figures to their actual vehicle configurations. [@F9GUIDE; @FALCONHEAVY; @S18; @SLSVEH]

China’s launcher names also require configuration and destination: Long March 5’s GTO reference and Long March 5B’s LEO module-delivery role describe different arrangements. Long March 2F supports crew transport to a LEO station, while newer lunar-launch development addresses departure toward the Moon. Chapter 16 supplies the industrial and mission context. [@LM5; @LM2F; @LM10]

Orbital-service vehicles can move a payload after initial launch, while servicing craft rendezvous with an existing client. Their required trajectories, maneuver duration and destination interfaces differ from an advertised launch capacity. MEV life extension and ION deployment illustrate different services; neither should be inferred from the shared label “space tug.” [@MEV; @OTVION]

Ground access depends on orbit geometry and the service network. High-latitude sites such as Svalbard offer frequent opportunities for many polar missions; a deep-space network uses sites around Earth to maintain access as Earth rotates. A relay can extend contact beyond a direct pass, but needs compatible terminals and allocated service. Chapter 18 connects those geometries to the infrastructure and provider. [@KSAT; @DSN; @TDRS]

Constellation geometry connects altitude and inclination to a service objective. Simultaneous navigation signals, moving broadband handovers and repeated observations impose different requirements on planes and spacing. A nominal population such as GPS's 24 slots or OneWeb's 648-spacecraft first-generation design is therefore an architectural measure, not a common-date fleet inventory. Chapter 19 compares these families. [@GPSORB; @ONEWEBORB]

Operational orbit records also change with drag, maneuvers and aging. A conjunction assessment depends on current orbit and uncertainty information, while a disposal plan needs evidence of the final trajectory and condition. Chapter 20 distinguishes assessment, coordination, command authority and the achieved end state. [@NASACARA; @ESACOLLISION; @ESAENV]

U.S. civil portfolios use different regions for different public purposes: Landsat's Sun-synchronous sampling supports a land record, GOES uses persistent GEO views, and Webb's Sun–Earth L2 environment supports infrared astronomy. Chapter 21 connects these geometries to sponsors, operators and international contributions. [@LAND; @GOES; @WEBBM]

National-security mission authority is independent of orbit class. A GEO communications satellite, a highly elliptical hosted payload and a proliferated LEO tracking architecture have different owners, users and operating chains. Chapter 22 maps those institutions; orbital placement alone does not identify operational command or classified performance. [@WGS; @EPS; @S6; @DIA]

China's program map includes complementary orbital regions: Fengyun uses polar and GEO families, BeiDou combines MEO and geosynchronous components, and Tiangong provides a LEO operating platform. Chapter 23 relates those geometries to public services, national infrastructure and institutional responsibilities. [@FENGYUN; @BDSORB; @CMSA]

National missions also illustrate different observing regions: India's Aditya-L1 uses the Sun–Earth L1 environment for solar investigation, while Canadian radar observation and multinational station operations use different LEO geometries. Chapter 24 connects these mission choices to institutional and partner contributions. The L1 region is distinct from a GNSS L1 signal designation. [@ADITYA; @RCM; @ISS]

The same orbit can host different industrial roles: a manufacturer supplies the spacecraft, an operator sells its service, and a servicing company may later support it. MEO communications hardware, GEO capacity and life-extension missions illustrate why orbit classification cannot identify company ownership or operational authority. Chapter 25 maps those business relationships. [@BOE; @SES; @MEV]

Supplier heritage also belongs to a mission environment: prior use in LEO does not establish suitability for every radiation, thermal or lifetime condition elsewhere. A disposal orbit, launch transfer and long-lived operating orbit impose different service demands on equipment and its assurance evidence. Chapter 26 maps the industrial and test institutions supporting those distinctions. [@NASAEEE; @ECSS; @GEVS]

## Summary

The most useful orbit description connects geometry to service. LEO provides proximity but usually requires many spacecraft for continuous coverage; MEO supports global navigation and a distinctive broadband market; GEO provides persistent regional views; highly elliptical trajectories extend dwell or scientific observing intervals. Polar and Sun-synchronous properties describe coverage and illumination, not separate altitude bands. Lunar, libration-point and solar trajectories require explicit reference frames and mission phases. Across all of them, distinguish the planned configuration, the spacecraft's current trajectory and the service actually available to users.
