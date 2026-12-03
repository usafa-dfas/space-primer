# Chapter 12. Enabling spacecraft technologies

## Overview

The same payload can require very different spacecraft support in a short-lived technology demonstration, a broadband constellation, a precision observatory or a planetary probe. Power, propulsion, thermal control, pointing, computing, software and links determine where it can operate and how reliably its measurements or services reach users. These technologies also define industrial dependencies: a small number of suppliers can support many competing spacecraft primes.

This chapter surveys the principal technology families through recognizable products, developers and mission applications. It emphasizes their demonstrated roles and practical significance. Solar arrays and batteries dominate Earth-orbit power; radioisotope systems enable selected distant or long-lived exploration missions; chemical and electric propulsion serve complementary transport and stationkeeping needs; and pointing, thermal and computing products turn a payload's potential into repeatable performance. Component descriptions explain these distinctions without providing a design handbook.

## 12.1 Technology families and mission environments {#enabling-technology-map}

The first organizing distinction is the mission environment. A frequently replenished LEO spacecraft, a 15-year-class GEO communications satellite and a distant probe face different eclipse cycles, radiation, communications delays and opportunities for recovery. A technology's maturity should be connected to those conditions. A flight in LEO establishes useful experience but not automatic qualification for every radiation or thermal environment. [@ESAENV; @ECSS; @NASAEEE]

| Enabling family | Recognizable products or suppliers | Mission contribution |
|---|---|---|
| Solar power and storage | Spectrolab and AZUR SPACE cells; Redwire roll-out arrays; spacecraft batteries | Energy generation, eclipse survival and payload availability |
| Chemical propulsion | Aerojet Rocketdyne thrusters; ArianeGroup propulsion products | Rapid orbit changes, attitude control, landing and maneuver capability |
| Electric propulsion | Safran PPS engines, Aerojet Rocketdyne Hall thrusters, Busek and QinetiQ products | Efficient use of propellant for orbit raising, stationkeeping and exploration |
| Thermal and cryogenic systems | Sunshields, radiators, multilayer insulation and instrument coolers | Keep equipment within operating limits and suppress instrument background |
| Attitude determination and control | Star trackers, reaction wheels and inertial sensors from specialist suppliers | Point payloads, antennas and arrays and sustain stable observations |
| Computing and software | BAE Systems RAD processors, Microchip radiation-tolerant devices, NASA flight software | Control, processing, fault management and mission adaptation |
| Communications and autonomy | Radios, optical terminals, navigation software and onboard processing | Deliver data and sustain operations beyond continuous ground intervention |

The products in a row are not universally interchangeable. Electrical interfaces, software, environment, production lead times and qualification define whether a candidate can serve a particular mission. Suppliers may provide both commercial and specially assured product lines; the relevant evidence belongs to the actual configuration. [@NASAEEE; @ECSS]

## 12.2 Solar generation, batteries and deployable arrays {#enabling-solar-power}

Solar cells and rechargeable batteries form the dominant power architecture for Earth-orbiting spacecraft. Solar generation supports payloads and charges batteries; storage sustains operation during eclipse and other periods when generation is insufficient. Solar-cell efficiency is one characteristic, while deployed area, pointing, degradation, shadowing and the required end-of-life output determine mission usefulness. Battery capability must likewise be understood over the expected charge cycles and thermal environment. [@NASAPOWER]

Spectrolab, a Boeing subsidiary, and Germany's AZUR SPACE are recognizable suppliers of high-efficiency multijunction space solar cells. These cells are components within a larger array assembly: a cell supplier, array integrator and spacecraft prime can be three different organizations. Procurement descriptions that credit “the solar array” should therefore identify whether the contribution is cells, blankets, deployment structures or the complete subsystem. [@SPECTRO; @AZUR]

Redwire's Roll-Out Solar Array (ROSA) uses a compactly stowed flexible array deployed into a larger structure. The ISS Roll-Out Solar Arrays (iROSA) augment station power and illustrate an operational application of the technology. Their significance is packaging and deployment of substantial collecting area, rather than a new energy source. Mission-specific installations have different dimensions, cell populations and outputs, so an ISS performance figure should not be assigned to every ROSA product. [@ROSA; @IROSANASA]

Saft is a major European supplier of spacecraft batteries, illustrating a different industrial role from solar-cell manufacture. Battery specifications include stored energy, cycle life, charge management and the mission thermal environment; a cell chemistry name alone does not establish service life. [@SAFT]

Large communications payloads make power generation and heat rejection central commercial capabilities. Small spacecraft instead operate within tighter volume and deployment constraints, while distributed constellations can allocate functions across many vehicles. Neither approach eliminates the need for eclipse energy or end-of-life margin. For long-lived products, continued availability of cells, batteries and qualified assembly processes can be as consequential as a new laboratory efficiency record.

## 12.3 Radioisotope and nuclear power {#enabling-nuclear-power}

A radioisotope power system converts heat from radioactive decay into electricity. It has no fission chain reaction and should be distinguished from a nuclear reactor. NASA and the U.S. Department of Energy cooperate on systems such as the Multi-Mission Radioisotope Thermoelectric Generator (MMRTG), used by Curiosity and Perseverance. An MMRTG supplies roughly 110 watts electrically near mission start, with output declining over time; the heat is also useful to the vehicle. That scale is appropriate to a rover architecture, not a substitute for a high-power communications satellite's array. [@MMRTG]

Radioisotope systems enable missions where sunlight, geometry or environmental conditions make solar power unattractive. Availability of radioisotope fuel and complete power units is therefore a program-level dependency. Solar power can still support selected outer-solar-system missions: Juno's large arrays demonstrate that destination alone does not dictate a single power choice. Mission duration, loads, trajectory and thermal design shape the decision. [@RPS; @JUNO]

Fission surface-power development addresses a different scale and operating model for sustained lunar or planetary activity. NASA and Department of Energy work investigates reactor-based systems for future surface infrastructure. Development awards and ground testing establish progress toward that objective; they are not evidence of an operating lunar power grid. Nuclear electric power must also be distinguished from nuclear thermal propulsion, which uses reactor heat to accelerate propellant rather than primarily producing spacecraft electricity. [@FISSION]

## 12.4 Chemical propulsion and transport functions {#enabling-chemical-propulsion}

Chemical propulsion provides thrust through energetic propellant reactions. Its role includes attitude control, rapid maneuvers, orbit insertion, landing and departure. Monopropellant systems simplify some aspects of feed and handling; bipropellant systems combine fuel and oxidizer for other performance and operational characteristics. Cold-gas systems are a separate approach using stored gas without a combustion reaction. These categories help place products in a mission, while detailed sizing belongs elsewhere. [@NASAPROP]

Aerojet Rocketdyne, now within L3Harris, supplies spacecraft thrusters and propulsion products as well as larger engines. ArianeGroup supplies European spacecraft propulsion and orbit-control products. Their spacecraft thrusters should not be confused with the launch engines carrying a mission from Earth. A mission can use one provider's launch vehicle, another company's transfer engine and a third supplier's attitude-control thrusters. [@ARPROP; @ARIANEPROP]

Lower-toxicity propellant efforts seek handling and operating advantages over traditional hydrazine systems. NASA's Green Propellant Infusion Mission (GPIM), launched in 2019, demonstrated the AF-M315E propellant and associated propulsion hardware. Sweden's ECAPS supplies High Performance Green Propulsion (HPGP) products based on a different propellant technology. “Green” is a comparative handling and environmental description, not a claim that a chemical system requires no precautions or has no mission constraints. Flight demonstration establishes particular hardware and operating experience, not equivalence between all alternative propellants. [@GPIM; @ECAPS]

Chemical and electric systems are often complementary. A spacecraft can use chemical propulsion for time-critical actions and electric propulsion for sustained orbit raising or stationkeeping. The configuration should be identified before describing a spacecraft simply as “all electric,” especially where separate attitude-control devices or launch-provided maneuvers contribute to its trajectory.

## 12.5 Electric propulsion: Hall and ion systems {#enabling-electric-propulsion}

Electric propulsion uses electrical energy to accelerate propellant. Hall thrusters and gridded ion engines provide high propellant efficiency with relatively low thrust, making them valuable where accumulated maneuver capability matters more than an immediate large acceleration. Power availability, operating time and thruster lifetime shape the useful mission envelope. A long electric orbit-raising phase can affect when an operator begins earning service revenue. [@NASAEP]

Safran's PPS family—named from the French Propulseur Plasma Stationnaire, or stationary plasma thruster— is prominent in European spacecraft; the PPS1350 flew on ESA's SMART-1 lunar mission, while larger products address communications-platform demand. Aerojet Rocketdyne's Hall systems and its Advanced Electric Propulsion System (AEPS) work connect U.S. commercial and exploration applications. AEPS is associated with the planned Gateway Power and Propulsion Element, a different maturity statement from a routinely operating lunar facility. [@SAFRANEP; @SMART1; @AEPS]

QinetiQ's T6 gridded ion thrusters power BepiColombo's solar-electric transfer capability. Four engines are carried, with operations using selected engines according to mission needs rather than all four firing continuously. The Mercury cruise illustrates how electric propulsion combines with planetary encounters and other spacecraft systems; the thruster is one part of the transfer architecture. [@T6; @BEPICOLOMBO]

Busek supplies electric-propulsion products across small-spacecraft and larger mission markets. Smaller Hall, electrospray and other electric devices broaden maneuver options for compact vehicles, but product-specific thrust, power, lifetime and flight experience must remain distinct. Starlink's use of electric propulsion illustrates another market: repeated, cost-sensitive production for orbit maintenance and disposal in a large constellation. [@BUSEK; @SX]

## 12.6 Thermal control, cryogenics and stable structures {#enabling-thermal}

Thermal control supports both equipment survival and measurement quality. Radiators reject heat; insulation limits unwanted exchange; heaters keep components above lower limits; heat pipes and related devices move energy within the spacecraft. A communications satellite must reject substantial electronics waste heat, while an infrared observatory also needs to suppress the thermal background seen by its instruments. Their shared vocabulary conceals very different operating objectives. [@NASATHERMAL; @WEBBM]

Webb's approximately tennis-court-sized five-layer sunshield separates the warm spacecraft environment from the cold telescope and instruments. Passive cooling supports much of the observatory, while MIRI requires an additional cryocooler to reach roughly 7 kelvin. This is a distinctive enabling system: a capable mid-infrared detector would lose much of its scientific value without the surrounding thermal architecture. A quoted detector temperature should not be assigned to the whole observatory. [@WEBBTHERMAL]

Earth-observation instruments and star trackers can also depend on detector cooling and stable alignment. Thermally induced motion can degrade pointing or calibration even when electronics remain within survival limits. Structures, mechanisms and contamination control consequently belong to the measurement chain, not merely to mechanical packaging. Large deployable reflectors, arrays and booms add another requirement: the geometry must be delivered and maintained after launch.

## 12.7 Pointing, navigation and mechanisms {#enabling-pointing}

Star trackers compare observed star patterns with a catalog to estimate orientation. Inertial sensors measure rotational motion; Sun sensors and other references provide additional modes. Reaction wheels exchange angular momentum to point the spacecraft, while thrusters or magnetic devices manage accumulated momentum where appropriate. Payload pointing also depends on structural stability and control software. An accurate attitude estimate is not identical to a stable image or beam. [@ATTITUDE]

Blue Canyon Technologies and Sodern are recognizable star-tracker suppliers; Honeywell supplies inertial and reaction-wheel products. These industrial names recur across mission classes because pointing components can be supplied to several primes. A product's accuracy or lifetime is configuration- and environment-specific, and a supplier's flight count may span hardware variants. [@BCT; @SODERN; @HONEYSPACE]

Mechanisms deploy arrays and antennas, steer instruments and support docking or sampling. Webb's deployment sequence and planetary sampling systems show how a comparatively small mechanism can enable a much larger mission. Qualification must address the actual loads, lubrication, environment and operating cycles. Robotics extends mechanisms into controlled interaction with equipment or terrain; the main payload examples are covered in Chapter 11.

## 12.8 Computing, radiation tolerance and software {#enabling-computing}

Space computers provide command handling, control, instrument processing and fault management. BAE Systems' RAD750 and RAD5545 are radiation-hardened processor product designations, while Microchip supplies radiation-tolerant field-programmable gate arrays and other space electronics. A field-programmable gate array (FPGA) implements configurable digital logic; it is not simply another name for a general-purpose processor. Spacecraft often combine several device classes. [@RAD; @MICROSPACE]

Radiation can cause cumulative degradation and single-event effects. Hardening, shielding, error correction, redundancy and recovery software address different mechanisms. A commercial processor can be useful within an appropriately designed mission, but its terrestrial performance rating does not establish radiation behavior or mission assurance. Conversely, a slower qualified processor can be appropriate for deterministic control while separate hardware handles data-intensive payload tasks. [@NASAEEE]

NASA's core Flight System (cFS) provides a reusable flight-software architecture and components; the Jet Propulsion Laboratory's F´, pronounced F Prime, is another open-source flight-software framework, used on missions including the Ingenuity Mars helicopter. Framework heritage reduces the need to recreate some services, while application logic, configuration and verification remain mission responsibilities. An open-source release is not certification of every system built with it. [@CFS; @FPRIME]

Onboard autonomy supports fault response, navigation, observation planning and data selection when continuous ground control is impractical. Distant missions face signal delay; large constellations face operating scale; imaging missions may filter or prioritize data before downlink. Autonomy therefore spans many levels of authority rather than one capability. Artificial intelligence claims should identify the task, operating constraints, verification and actual flight use.

### National portfolios and supply continuity

China's CAST and other national institutions integrate propulsion, power, pointing and computing into communications, navigation, exploration and station programs. The DFH platform lineage and Tiangong illustrate the breadth of that demand. India's ISRO and Japanese and European spacecraft industries similarly maintain domestic technology and supplier portfolios. A survey should not infer the same component provenance from similar mission performance: national qualification systems, export controls and industrial policy can produce different supply chains. [@DFH; @CAST; @CMSA; @ISROBUS; @DS2000]

## 12.9 Links, suppliers and capability transitions {#enabling-integration}

Radio and optical links connect onboard capability to the rest of the architecture. A high-rate payload needs storage, processing, antenna pointing and ground access; optical crosslinks need compatible terminals and network control. TESAT's terminal products and NASA's optical demonstrations show how a component family can enable new network behavior without replacing every radio function. The spectrum appendix and Chapter 11 cover the links' operating roles. [@TESAT; @NASAOPTICAL]

Technology readiness is best described through evidence: laboratory operation, environmental qualification, a flight demonstration, repeated mission use and sustained production are different achievements. Availability also matters. A component can be technically mature yet difficult to buy because a process or supplier has changed. Maintaining capability requires configuration records, qualified replacements, production continuity and test facilities alongside new inventions. Chapter 13 develops these standards and heritage distinctions.

## Summary

Enabling technologies connect payload ambitions to workable missions. Solar and radioisotope power, chemical and electric propulsion, thermal and pointing systems, computing, software and links each address distinct constraints. Their importance is visible in named applications: roll-out station arrays, rover power systems, electric transfers, Webb's cold instruments and reusable flight software. A credible technology profile identifies the actual product, supplier, configuration, mission and maturity, then explains the capability and industrial dependency it creates.
