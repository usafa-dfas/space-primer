# Chapter 20. Mission operations and service continuity

## Overview

Mission operations turns hardware into sustained capability. It begins before launch with preparation and rehearsal, continues through initial acquisition and commissioning, and extends into routine service, anomalies, replenishment and retirement. The operating organization must know the spacecraft's condition, plan its activities, authorize commands, interpret results and maintain useful service for its customers. A healthy spacecraft, a completed contact and an available end-user service are related but different outcomes.

This chapter surveys that lifecycle and the organizations, products and shared services supporting it. It covers public and commercial control, fleet automation and autonomy, conjunction coordination, space weather, cybersecurity, service recovery and end-of-life arrangements. It identifies decision authority and the evidence of continuity without giving spacecraft-control or attack procedures. Ground infrastructure has its main survey in Chapter 18; constellation architectures are mapped in Chapter 19. [@ESOC; @AMMOS; @KSAT; @ESAENV; @S49]

## 20.1 Operating roles and the service lifecycle {#operations-lifecycle}

The spacecraft owner, mission authority, operations contractor and user may be different entities. One team can run the control center while another approves payload tasks; an agency may retain mission decisions while buying ground contacts and support. A commercial operator may manage both spacecraft and service network. Contracts, procedures and interface agreements establish those responsibilities before operations become time-critical. [@ESOC; @NSNGROUND; @SSCSPACE]

The lifecycle below separates physical and service milestones. The names of phases vary between programs, but the distinctions apply across mission classes.

| Phase | Main objective | Evidence of completion or continuity |
|---|---|---|
| Preparation and rehearsal | Establish the team, configuration, interfaces and plans | Validated procedures, simulations and accepted ground support |
| Launch and early operations | Acquire the spacecraft and establish a known condition | Communications, power, attitude and required deployment results |
| Transfer and orbit raising | Reach the mission's intended geometry | Navigation and maneuver results under the applicable plan |
| Commissioning | Verify spacecraft, payload and ground performance together | Calibrated or tested functions and acceptance decisions |
| Routine mission or service | Deliver the authorized mission output | Health, quality, timeliness and user availability under defined measures |
| Anomaly and recovery | Diagnose a departure and restore a safe useful state | Reviewed evidence, approved response and validated return to service |
| Retirement and disposal | End service and implement the end-of-life plan | Recorded final configuration and disposal or transfer evidence |

These phases can overlap: a growing constellation may commission new satellites while earlier generations serve customers and older units retire. A probe may spend years in cruise between brief critical encounters. A station requires continuous habitation support while experiments and visiting vehicles change. Their operations share disciplines but have different cadence and consequences. [@SX; @BEPICOLOMBO; @ISS]

## 20.2 Public agencies, operators and contractors {#operations-organizations}

NASA centers and the Jet Propulsion Laboratory organize operations around mission responsibilities, instruments, science teams and supporting networks. JPL's Advanced Multi-Mission Operations System (AMMOS) supplies reusable capabilities across programs, while the Deep Space Network provides communications and navigation support. The mission team still decides how observations, constraints and objectives fit into an approved plan. Sharing tools or antennas does not merge scientific authority across missions. [@AMMOS; @DSN; @WEBBCAL]

The European Space Operations Centre (ESOC), within the European Space Agency (ESA), supports mission control, flight dynamics, ground infrastructure and operational preparation. Estrack supplies supporting station access. Other national agencies maintain their own centers and cooperate through defined cross-support and data arrangements. An international mission can have separate spacecraft, instrument and science operations teams in different countries. [@ESOC; @ESTRACK; @ISTRAC; @JAXAGROUND]

China's Beijing Aerospace Control Center is associated with crewed and exploration mission operations, while Xi'an Satellite Control Center supplies satellite-control and tracking capabilities. The China Manned Space Agency's mission accounts connect these facilities to the wider crewed program. India's ISRO Telemetry, Tracking and Command Network (ISTRAC) and Japan's Tsukuba Space Center illustrate other national operating infrastructures. Spacecraft, instrument and science responsibilities can remain distributed even where one center coordinates the flight. [@CMSA; @S30; @ISTRAC; @JAXAGROUND]

The U.S. National Oceanic and Atmospheric Administration (NOAA) and the European Organisation for the Exploitation of Meteorological Satellites (EUMETSAT) emphasize continuity of environmental data delivery and quality, with users depending on repeated products. Commercial satellite operators add network management, contracted availability, customer priorities and business continuity. SpaceX's fleet and network operations, SES's managed services and commercial observation providers show different combinations of spacecraft control and product delivery. [@GOES; @METOP; @SX; @SES; @PLANETW]

Ground-service providers such as Kongsberg Satellite Services (KSAT) and SSC Space can supply supporting operations within an agreed scope. GMV and Kratos supply software and infrastructure used by different customers. Recognizing a vendor's logo does not establish that it holds mission authority or makes every maneuver decision. The useful account names the service supplied, retained decisions and handover between organizations. [@KSAT; @SSCSPACE; @GMVGROUND; @KRATOSGROUND]

## 20.3 Commissioning, calibration and operational acceptance {#operations-commissioning}

Initial contact establishes a communications path, not a fully verified mission. The team must assess deployments, configuration, navigation, payload behavior and the ground chain. Some spacecraft then raise their orbits or move into assigned positions. Electric-propulsion transfers can take substantial time, so a launch population and an accepted service population should remain distinct. [@ESAORB; @NASAPROP; @S47]

Commissioning combines functional testing with measurement and service checks. An imaging mission needs geolocation, calibration and product validation; a communications mission needs usable links, routing and terminal interoperability; a navigation system needs orbit, clock, signal and monitoring evidence. Acceptance depends on the program's required capability, not a universal number of days after launch. [@WEBBCAL; @LAND; @GPSMOD; @BOE]

Webb illustrates the wider measurement chain: telescope and instrument performance, calibration, pointing and the processing pipeline all contribute to scientific products. Weather operations similarly depend on instrument and downstream product quality. A visually striking first image can be an important milestone without establishing every intended observation mode or routine product. [@WEBBCAL; @ABI]

In a constellation, staged acceptance also protects the wider fleet. New software or hardware can be introduced in controlled increments, with monitoring and a defined decision to broaden use. The key record is the configuration actually accepted and serving users. A common platform name does not establish that every generation has identical payloads or interfaces. [@S6; @NASA-SE]

## 20.4 Planning, automation and human authority {#operations-automation}

Routine planning allocates power, thermal and pointing opportunities, payload time, storage, contacts and user priorities. It connects orbit prediction and ground availability to the mission's desired output. A science observatory, a commercial imaging fleet and a broadband network optimize different objectives; the existence of automated scheduling does not make their operating rules interchangeable. [@AMMOS; @GMVGROUND; @NSNGROUND]

Automation executes defined tasks such as checking telemetry limits, scheduling contacts, routing data and preparing repeatable activities. Autonomy adds onboard decisions within a delegated envelope, useful when light-time delay, limited contact or fleet scale makes continuous ground intervention impractical. Fault protection can preserve the vehicle without preserving the full user service. A safe mode is often a deliberate reduced-capability state rather than evidence that the mission is operating normally. [@CFS; @FPRIME; @NASA-SE]

Human authority remains essential to defining limits, reviewing unusual conditions and accepting mission risk. Teams rehearse critical events and degraded scenarios, maintain configuration records and separate command preparation from approval as appropriate. For a constellation, software can reduce repetitive workload while a shared error can affect many vehicles. Recovery planning and staged change control therefore scale with automation rather than becoming unnecessary. [@ECSS; @NASA-SE]

Claims of artificial intelligence should identify the task and actual operational use: selecting observations, screening imagery, forecasting anomalies or supporting planning are different functions. A product demonstration does not establish authority for unsupervised mission-critical actions. The practical measure is whether the implemented system reliably supports the intended decisions under the mission's constraints.

## 20.5 Conjunction assessment and coordination {#operations-conjunctions}

Conjunction assessment identifies close-approach situations and evaluates the available information. It relies on object observations, orbit estimates, uncertainty, timing and the spacecraft's maneuver capabilities. A close predicted approach is not automatically a collision or an instruction to maneuver. The decision needs current data, mission constraints and coordination with other responsible parties. [@NASACARA; @SPACETRACK; @CCSDSPUB]

Space-Track is a recognizable U.S. source of orbital information and related services. Civil developments include the U.S. Department of Commerce's Traffic Coordination System for Space (TraCSS), associated with the Office of Space Commerce. ESA conducts collision-avoidance work for its missions and shares technical context. Their public services, catalogs and warning products have different scope and operating arrangements; no general data product transfers command of a customer's spacecraft to the publisher. [@SPACETRACK; @TRACSS; @ESACOLLISION]

Commercial providers add observations, analytics and operational tools. LeoLabs supplies radar-based tracking and related services; COMSPOC, named from Commercial Space Operations Center, provides space-domain analytics; Slingshot Aerospace and Kayhan Space offer coordination or decision-support products. A provider can improve data or workflow without becoming the authority that accepts every mission consequence. [@LEOLABS; @COMSPOC; @SLINGSHOT; @KAYHAN]

A Conjunction Data Message (CDM) is a standardized exchange format, not proof that two parties have the same estimate or interpretation. Coordination must identify the object, data currency, assumptions and planned activity through agreed channels. When both spacecraft can maneuver, inconsistent or uncommunicated plans can undermine an otherwise sensible assessment. The value of interoperability is reliable exchange and decision support, not merely the ability to open a file. [@CCSDSPUB; @NASACARA]

## 20.6 Space weather and the operating environment {#operations-space-weather}

Space weather affects spacecraft electronics, radio propagation, navigation and the atmosphere. Solar activity can change drag in low Earth orbit (LEO), altering orbit prediction and propulsion needs. Energetic particles can affect instruments and electronics. Consequences depend on orbit, hardware, mission phase and the ground or user system; an alert is not a uniform predicted effect on every satellite. [@SWPC; @NASAEEE; @ESAENV]

NOAA's Space Weather Prediction Center (SWPC) supplies monitoring, forecasts and alerts for operational users. The United Kingdom's Met Office Space Weather Operations Centre (MOSWOC) provides another national service. ESA's space-weather activities connect observations, models and services, while scientific missions such as SOHO and SDO contribute measurements within a wider system. Research observations and an accepted operational forecast are related but different products. [@SWPC; @MOSWOC; @ESASPACEWEATHER; @SOHO; @SDO]

Operators connect advisories to mission-specific actions and constraints. A launch or orbit-raising campaign, a precision navigation user and a protected instrument can face different consequences from the same event. Long-term exposure, eclipse cycles, contamination, aging and propellant consumption add other environmental and lifetime concerns. Service continuity therefore requires trending and planning as well as reacting to dramatic events. [@NASAEEE; @NASATHERMAL; @GPSAPP]

## 20.7 Cybersecurity and anomalies across the service chain {#operations-cyber-anomalies}

The service chain includes spacecraft, links, ground systems, cloud infrastructure, software, credentials and user equipment. Cybersecurity protects command authority, information integrity and service availability across those interfaces. Radio interference, a software defect, a cyber incident and a hardware failure can all interrupt a service while requiring different diagnosis and response. Neither an outage nor a proximity event establishes hostile action by itself. [@NISTSPACE; @CISASPACE; @DIA]

Space-specific guidance from the U.S. National Institute of Standards and Technology (NIST) and broader infrastructure guidance from the Cybersecurity and Infrastructure Security Agency (CISA) connect risk management with commercial satellite and ground infrastructure. CCSDS Space Data Link Security (SDLS) addresses specified link-security functions; using a protocol does not establish that every endpoint, key-management process or operational workflow is secure. [@NISTSPACE; @CISASPACE; @CCSDSPUB]

Anomaly handling begins with preserving a known condition and assembling evidence. Teams distinguish symptoms, likely causes and confirmed causes; assess commonality across the fleet; and validate recovery before restoring the full service. Customers may require alternate links, replacement products or priority arrangements while the spacecraft remains healthy but unavailable to them. The technical recovery and the business restoration can consequently occur at different times. [@NASA-SE; @S49]

This is also why common software, shared suppliers and centralized ground services can create correlated risks. Redundant spacecraft do not address every failure of a common network or update. Diversified access, protected control, tested recovery and compatible alternatives contribute different forms of continuity. [@S49; @ECSS]

## 20.8 Replenishment, retirement and useful continuity {#operations-retirement}

Service measures should state their boundary: spacecraft availability, completed observations, delivered data, customer link availability and forecast-product timeliness are different quantities. An operator can retain a healthy fleet while ground outages affect customers, or preserve service despite an individual spacecraft failure by using spare capacity. The meaningful continuity measure follows what the user is promised. [@KSAT; @SES; @GOES]

Replenishment connects industrial production, launch, commissioning and user integration. A replacement may restore a slot, add capacity or introduce a new generation. Its availability must be synchronized with retiring spacecraft, terminal support and ground software. For public measurements, continuity also includes calibration and overlap sufficient to compare records across generations. [@LAND; @S47; @S6]

End-of-life planning addresses disposal, remaining propellant or energy sources, continued identification and final service handover. Geostationary Earth orbit (GEO) missions may move to a disposal region; LEO spacecraft may lower their orbits for reentry. Passivation reduces stored-energy hazards after the mission. A disposal command or an announced retirement is different from evidence of the final outcome. [@ESAENV; @ISO24113]

Servicing can extend a valuable mission or support relocation, but requires its own client, interfaces and operating authority. Mission Extension Vehicle (MEV) life extension demonstrates one approach; it is not equivalent to refueling any satellite. Retirement and replenishment decisions therefore combine engineering condition, service demand, safety, access and economics. [@MEV; @CONFERS]

## Summary

Mission operations sustains useful service across preparation, commissioning, routine activity, anomalies and retirement. Public agencies, commercial operators, ground providers, software suppliers and shared safety and weather services have distinct responsibilities. Automation, additional spacecraft and external data can improve capability, but their value depends on clear authority, compatible interfaces and validated decisions. Evaluate continuity at the user-service boundary and follow configuration, recovery and disposal evidence through the full lifecycle.
