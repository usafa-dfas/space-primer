# Appendix. Orbits and operating regions {#orbit-reference}

## Overview

An orbit label describes a particular aspect of a mission’s geometry. Low, medium and geostationary Earth orbits distinguish altitude or period; polar and Sun-synchronous describe orientation and illumination; highly elliptical describes shape. Cislunar space is a region containing several orbit families. These categories overlap: a satellite can be in low Earth orbit, near-polar and Sun-synchronous at the same time. This appendix connects those labels to their principal uses and significant systems. Altitudes are approximate heights above the named body’s surface, unless a distance from its center is explicitly stated. [@ESAORB]

## Reading an orbit description {#orbit-elements}

A useful reference description gives the central body, altitude range, inclination and period. For an elliptical orbit, perigee and apogee are the closest and farthest points from Earth; perilune and apolune are the corresponding lunar terms. Semimajor axis describes size and eccentricity describes departure from a circle. Inclination measures the orbit plane’s tilt to the reference plane; the right ascension of the ascending node and argument of periapsis specify orientation. An epoch and a position along the orbit complete a time-specific description. These elements matter when two missions share an altitude but cover different regions. [@ESAORB; @NASABSF]

For Sun-synchronous missions, local solar time at the ascending or descending equator crossing is often more informative than a longitude. For communications, service latitude, period and ground visibility explain much of the architecture’s value. Nominal altitudes below identify an orbit family, not a current tracking solution or a fleet count.

## Low Earth orbit and very low Earth orbit {#orbit-leo}

**Low Earth orbit (LEO)** generally extends to about 2,000 km. Useful long-lived missions usually operate hundreds of kilometres above Earth; drag increasingly limits lifetime toward the lower end. **Very low Earth orbit (VLEO)** commonly means the lower portion, roughly below 450 km, but has no universally fixed boundary. It offers closer views and shorter propagation paths while imposing greater drag and replenishment or propulsion demands. [@ESAORB; @ESAENV]

The main uses are broadband, crewed laboratories, reconnaissance, environmental observation and missile tracking. Shorter links and smaller footprints favor large constellations for continuous communications. Earth-observation missions instead balance resolution, revisit and coverage. The following systems show the breadth of LEO activity. [@SX; @EUT; @ISS; @S6]

| System or family | Approximate geometry | Principal significance |
|---|---|---|
| Starlink and OneWeb | Starlink uses multiple shells at several hundred kilometres; OneWeb’s first-generation constellation operates near 1,200 km | Large broadband networks; constellation design and ground access determine coverage rather than altitude alone. [@SX; @EUT; @ONEWEBORB] |
| International Space Station and Tiangong | Crewed laboratories at roughly 400 km; the ISS has about 51.6° inclination | Sustained crew access, experiments and servicing in Earth orbit. [@ISS; @CMSA] |
| Landsat 9 and NISAR | About 705 km and 747 km respectively; Sun-synchronous | Repeat measurements of land, ice and environmental change. [@LAND; @S46] |
| Proliferated Warfighter Space Architecture (PWSA) | LEO architecture with multiple orbital planes and acquisition tranches | Distributed transport, missile warning and tracking; different layers perform different missions. [@S6; @SDA] |

## Polar, Sun-synchronous and repeat-ground-track orbits {#orbit-sso}

A **polar orbit** has an inclination near 90°, enabling high-latitude coverage as Earth rotates beneath the ground track. A **Sun-synchronous orbit (SSO)** has a precessing plane that maintains approximately the same local solar time at successive passes. Most familiar Earth-observation examples are retrograde, near-polar LEO missions, often around 600–850 km and 97–99° inclination. These are common operating ranges, not the definition of SSO. Consistent illumination helps comparisons across dates, but it does not by itself make a radar measurement or a weather product equivalent to an optical image. [@ESAORB]

Landsat 9 combines a 705 km orbit with a 16-day ground-track repeat. NISAR combines roughly 747 km with a 12-day repeat. Copernicus Sentinel-1 provides radar observations from roughly 693 km, while Sentinel-2 supplies multispectral observations from roughly 786 km. Their systematic sampling supports long environmental records. A repeat-ground-track cycle describes when the ground track recurs; a constellation’s opportunity to revisit a target can be much shorter. [@LAND; @S46; @SENTORB]

Polar coverage also matters to communications. Iridium’s near-polar constellation reaches high latitudes poorly served by equatorial geostationary systems. It is a polar LEO network, not a Sun-synchronous imaging mission. [@IR; @IRORBIT]

## Medium Earth orbit {#orbit-meo}

**Medium Earth orbit (MEO)** lies between LEO and the geosynchronous altitude, conventionally above about 2,000 km and below about 35,786 km. Navigation constellations dominate its strategic role: broad footprints allow a manageable fleet to provide multiple simultaneous signals across large areas. MEO also supports high-throughput communications. [@ESAORB; @GNSS]

| System | Approximate altitude | Main role and significance |
|---|---|---|
| Global Positioning System (GPS) | 20,200 km; roughly 12-hour period | U.S. global navigation and timing infrastructure with extensive civil and military dependence. [@GPSORB] |
| GLONASS | 19,100 km | Russia’s independent global navigation constellation. [@GNSS; @ESAORB] |
| Galileo | 23,222 km | European Union global navigation and timing, with independently governed services. [@S47; @GALORB] |
| BeiDou | MEO component near 21,500 km, alongside geostationary and inclined geosynchronous spacecraft | China’s mixed-orbit navigation architecture combines global reach with regional geometry. [@GNSS; @BDSORB] |
| O3b mPOWER | Near 8,000 km | SES’s managed broadband network bridges the coverage and propagation characteristics of lower and geostationary systems. [@SES; @BOE] |

## Geosynchronous and geostationary orbits {#orbit-geo}

A **geosynchronous orbit (GSO)** matches Earth’s sidereal rotation period, approximately 23 hours 56 minutes. Its semimajor axis is about 42,164 km from Earth’s center. **Geostationary Earth orbit (GEO)** is the circular, equatorial, prograde special case at about 35,786 km altitude: the spacecraft remains near a fixed longitude in the ground observer’s sky. An inclined or eccentric geosynchronous spacecraft moves across that sky during the day. GEO and GSO therefore should not be treated as interchangeable descriptions of visibility. [@ESAORB]

Geostationary spacecraft support regional broadcast, fixed and mobile communications, persistent weather imagery and strategic sensing. Wideband Global SATCOM (WGS), Advanced Extremely High Frequency (AEHF), ViaSat-3 and SES’s GEO fleet exemplify communications; GOES and Meteosat provide weather coverage; the Space Based Infrared System (SBIRS) includes geosynchronous missile-warning spacecraft. Large footprints and stable pointing are valuable, but propagation delay is greater than for LEO links, and viewing geometry deteriorates toward the poles. [@WGS; @AEHF; @VIA; @SES; @GOES; @MTG; @S8]

Inclined geosynchronous orbits improve regional geometry for navigation services. BeiDou uses them alongside its MEO and GEO components. Japan’s Quasi-Zenith Satellite System (QZSS) uses inclined geosynchronous spacecraft to spend substantial time high in the sky over Japan, supplemented by geostationary spacecraft. This geometry serves a regional user population rather than duplicating a global MEO constellation. [@BDSORB; @QZSSORB]

## Highly elliptical orbits {#orbit-heo}

**Highly elliptical orbit (HEO)** means an orbit with a large difference between perigee and apogee. A spacecraft spends more time near apogee, enabling long dwell over a selected hemisphere. HEO sometimes means *high Earth orbit*, usually above geosynchronous altitude, in other publications; this primer spells out that different meaning rather than using the same abbreviation for both. [@ESAORB; @NASABSF]

Molniya-type orbits typically have a roughly 12-hour period, inclination near 63.4°, a perigee of a few hundred to about 1,000 km and an apogee near 40,000 km. The historical Soviet/Russian Molniya communications system illustrates their high-latitude use. Tundra-type orbits are elliptical geosynchronous orbits, usually near the same inclination, with a roughly 24-hour period. Neither term defines a single universal pair of altitudes. [@MOLNIYA]

Space Norway’s Arctic Satellite Broadband Mission (ASBM) uses a different highly elliptical design: approximately 8,100–43,500 km altitude, 63° inclination and a 16-hour period. Its two spacecraft carry communications payloads serving northern regions, including U.S. Enhanced Polar System–Recapitalization payloads. Chandra illustrates another HEO use: an elongated Earth orbit provides long observing intervals for X-ray astronomy outside much of Earth’s obstructing environment. It is not a high-latitude communications architecture. [@ASBMORB; @EPS; @CHANDRA]

## Transfer and disposal orbits {#orbit-transfer}

A **geostationary transfer orbit (GTO)** is an intermediate trajectory, commonly with a low perigee and an apogee near geostationary altitude. The spacecraft subsequently changes its energy and inclination to reach its operating orbit. Supersynchronous transfers have an apogee above GEO; electric-propulsion orbit raising may take an extended period. A launch into GTO therefore does not establish that a communications satellite is ready for service. Falcon 9 supports GTO delivery among its launch services, and GEO communications and weather fleets are major users of transfer trajectories. [@ESAORB; @S15]

Disposal geometry is also distinct from a mission orbit. A GEO spacecraft can be raised into a graveyard orbit above the protected operating region; a LEO mission may lower its orbit for atmospheric reentry. The appropriate disposal trajectory depends on applicable requirements and the spacecraft’s properties. These are end-of-life arrangements, not additional service constellations. [@ESAENV]

## Cislunar and lunar orbit families {#orbit-cislunar}

**Cislunar space** encompasses the Earth–Moon operating region; it has no single orbital altitude. Distances must identify whether they are measured from Earth, the Moon or another reference. Earth orbits, lunar orbits and trajectories shaped by both bodies coexist within this region. Communications access, eclipses, surface visibility and transfer opportunities determine which family a mission uses. [@NASABSF; @CAPSTONE]

| Family | Geometry and principal use | Significant systems or missions |
|---|---|---|
| Low lunar orbit | Usually tens to a few hundred kilometres above the lunar surface; polar geometry supports mapping | NASA’s Lunar Reconnaissance Orbiter (LRO) established a major lunar mapping record from an initial orbit near 50 km; its orbit changed during the mission. [@LRO] |
| Elliptical lunar orbit | Low and high portions provide different surface viewing and relay opportunities | Queqiao-2 supported Chang’e-6; Lunar Pathfinder is a planned commercial relay. Their mission geometries should not be conflated with an Earth-orbit altitude category. [@LUNAR; @S37] |
| Near-rectilinear halo orbit (NRHO) | An elongated three-body orbit, with the planned Gateway family ranging from a few thousand to roughly 70,000 km above the Moon over about 6.5 days | CAPSTONE demonstrates navigation and operations relevant to Gateway’s planned orbit. Gateway is a planned facility, not an operational station in this edition. [@CAPSTONE; @GATEWAYORB] |
| Distant retrograde orbit (DRO) | A distant lunar-region orbit, with motion retrograde in the Earth–Moon rotating frame; distance can be tens of thousands of kilometres from the Moon | Orion’s Artemis I mission used a DRO as a test environment. DRO and NRHO have different geometry and mission-access characteristics. [@ARTEMISIORB] |

## Libration-point and heliocentric trajectories {#orbit-lagrange}

**Lagrange points** are locations of balance in a rotating two-body model. Missions operate around or near them on halo or Lissajous trajectories rather than sitting motionless at a point. Sun–Earth L1 and L2 are each about 1.5 million km from Earth, on the Sun-facing and anti-Sun sides respectively. These are Sun–Earth locations, distinct from the Earth–Moon points used in cislunar discussions. [@NASALAGR]

The Solar and Heliospheric Observatory (SOHO) operates near Sun–Earth L1, supporting continuous solar observations. The James Webb Space Telescope (JWST) and Euclid operate near Sun–Earth L2, where observing geometry and thermal conditions support astronomy. A **heliocentric orbit** instead describes an orbit around the Sun: Parker Solar Probe’s highly elliptical solar trajectory enables close solar encounters. Juno, once at Jupiter, is in a Jupiter-centered orbit. The central body is therefore essential to interpreting an orbit label or an altitude. [@SOHO; @WEBBM; @EUCLID; @PARKER; @JUNO]

## Summary

Altitude, shape, orientation and central body answer different questions. LEO supports proximity and frequent replenishment; MEO supports broad navigation coverage and specialized broadband; GEO supports persistent regional views; highly elliptical designs extend dwell over selected regions. Polar and Sun-synchronous geometry organizes Earth observation, while lunar and libration-point families enable exploration and relays. An orbit describes where a system operates; the payload, ground network and access arrangements determine the service it delivers.
