"""The Lexicon - Version 64 (2026-12-04)

Cumulative source-linked technical lesson and engineering update. Preserves versions 61–63.
"""

import ast
import difflib
import re
import tkinter as tk
from pathlib import Path
from tkinter import ttk

BASE_LEXICON = "Lexicon61.py"
PREVIOUS_EXTENSION = "Lexicon62.py"

LEXICON_63_TERMS = {
    "rail kit": "A rail kit is the matched mechanical hardware used to mount and support a rack server or other device inside a standard equipment rack. Correct installation requires compatible left and right rails at the same rack-unit height, fully engaged with the rack posts and chassis so the equipment can be inserted, retained, and serviced safely.",
    "blanking panel": "A blanking panel is a solid panel installed in unused rack-unit openings to prevent supply air from bypassing equipment or mixing with hot exhaust. In hot-aisle/cold-aisle data centers, blanking panels help preserve front-to-back airflow and reduce recirculation into server inlets.",
    "cable management arm": "A cable management arm is a hinged or sliding rack accessory that organizes power, network, and management cables while allowing a rail-mounted server to extend for service. Proper slack and routing prevent connectors from being pulled, pinched, heated, or blocked by fans and serviceable components.",
    "joint-space planning": "Joint-space planning generates robot motion directly in joint coordinates, such as individual joint angles or displacements, between a start and goal configuration. It makes joint limits straightforward to evaluate, but a simple path in joint space does not generally produce a straight end-effector path in Cartesian space.",
    "time scaling (robotics)": "Time scaling in robotics maps elapsed time to progress along a geometric path, commonly with a path parameter s(t) that advances from 0 to 1. It lets engineers change velocity and acceleration profiles without changing the underlying path geometry.",
    "via point (robotics)": "A via point is an intermediate robot configuration or pose used to shape a trajectory around fixtures, align a tool before contact, or enforce process geometry. Adjacent trajectory segments should meet with sufficient continuity so the robot does not require impossible instantaneous changes in velocity or acceleration.",
    "minority-carrier injection": "Minority-carrier injection is the increase of minority charge carriers on the opposite side of a forward-biased PN junction as carriers cross the reduced junction barrier. Their diffusion and recombination in the quasi-neutral regions are central to the forward-current behavior of an ideal PN-junction diode.",
    "Shockley diode equation": "The Shockley diode equation models the idealized current-voltage relationship of a PN-junction diode as I = Is[exp(Vd/(nVt)) - 1]. It links diode current to junction voltage, saturation current, thermal voltage, and ideality factor and explains the approximately exponential rise of forward current.",
    "ideality factor": "The ideality factor is the dimensionless n term in the diode exponential equation that modifies the slope of the current-voltage characteristic. Values near 1 are associated with diffusion-dominated behavior, while larger values can indicate recombination or other non-ideal transport mechanisms.",
    "diffusion capacitance": "Diffusion capacitance is the incremental capacitance associated with stored minority-carrier charge in a forward-biased semiconductor junction. It becomes important at substantial forward current and helps explain diode switching delay and reverse-recovery behavior.",
    "mass flow controller (MFC)": "A mass flow controller (MFC) is an integrated device that measures gas mass flow and adjusts an internal control valve to make actual flow follow a commanded setpoint. Semiconductor process tools use MFCs for repeatable gas dosing because film growth, etch rate, plasma chemistry, and chamber conditioning can depend on precise flow ratios.",
    "valve manifold box (VMB)": "A valve manifold box (VMB) is an enclosed distribution assembly in a semiconductor gas-delivery system that contains valves and related components used to route, isolate, and distribute process gases from facility supply lines toward tools. Its design supports controlled branching, maintenance isolation, containment, and interlocked operation.",
    "purge sequence (semiconductor gas)": "A purge sequence is the prescribed order of valve operations and inert-gas flow used to clear hazardous or contaminating process gas from lines, manifolds, and components before maintenance, source changes, or operating transitions. The sequence must be followed as designed because incorrect valve states can create exposure, contamination, ignition, or reaction hazards.",
    "ANSI device number": "An ANSI device number is a standardized numerical function code used on power-system protection and control drawings to identify equipment or relay functions independently of vendor naming. Examples include 50 for instantaneous overcurrent, 51 for time overcurrent, 52 for an AC circuit breaker, and 87 for differential protection.",
    "CT saturation": "Current-transformer (CT) saturation occurs when a CT core is driven beyond the range in which secondary current accurately reproduces primary current. The resulting waveform distortion or reduced secondary magnitude can cause protective relays to misjudge fault conditions, so CT ratio, burden, core capability, and expected fault current matter in protection design.",
    "active parameters (AI)": "Active parameters are the subset of a model's total learned parameters that participate in computation for a particular token or inference step. In sparse mixture-of-experts models, the active-parameter count can be far smaller than the total parameter count because a router sends each token through only selected expert blocks.",
    "linear redriver": "A linear redriver is a signal-conditioning device that amplifies and reshapes a high-speed electrical signal to compensate for channel loss without fully retiming the data as a retimer does. In short-reach data-center links, redrivers can extend direct-attach copper reach with relatively low power and implementation complexity.",
    "scale-across connectivity": "Scale-across connectivity links distributed compute infrastructure across larger physical domains such as rows, buildings, campuses, or regions rather than only within one rack or cluster. In AI infrastructure it describes the networking layer that connects pools of compute across distance while preserving high aggregate bandwidth and manageable operational complexity.",
}

LEXICON_63_METADATA = {
    "rail kit": {"source_title": "OSDCTC.004: Server Rack-and-Stack — Rail Kits, U Positions, Airflow, Power, Network, and Verification", "source_url": "https://bitcoinversus.tech/2026/10/06/osdctc-004-server-rack-and-stack-rail-kits-u-positions-airflow-power-network-verification/", "why_it_matters": "Foundational mechanical vocabulary for safe rack-and-stack work and serviceability."},
    "blanking panel": {"source_title": "OSDCTC.004: Server Rack-and-Stack — Rail Kits, U Positions, Airflow, Power, Network, and Verification", "source_url": "https://bitcoinversus.tech/2026/10/06/osdctc-004-server-rack-and-stack-rail-kits-u-positions-airflow-power-network-verification/", "why_it_matters": "Connects rack installation quality directly to cooling efficiency and inlet-air control."},
    "cable management arm": {"source_title": "OSDCTC.004: Server Rack-and-Stack — Rail Kits, U Positions, Airflow, Power, Network, and Verification", "source_url": "https://bitcoinversus.tech/2026/10/06/osdctc-004-server-rack-and-stack-rail-kits-u-positions-airflow-power-network-verification/", "why_it_matters": "Explains how rack cabling remains connected and serviceable when sliding servers are extended."},
    "joint-space planning": {"source_title": "OSREC.004: Robot Trajectory Planning — Joint Space, Cartesian Paths, Time Scaling, Velocity, Acceleration, and Jerk", "source_url": "https://bitcoinversus.tech/2026/10/06/osrec-004-robot-trajectory-planning-joint-space-cartesian-paths-time-scaling-velocity-acceleration-jerk/", "why_it_matters": "Separates robot motion planned in actuator coordinates from motion constrained by tool geometry."},
    "time scaling (robotics)": {"source_title": "OSREC.004: Robot Trajectory Planning — Joint Space, Cartesian Paths, Time Scaling, Velocity, Acceleration, and Jerk", "source_url": "https://bitcoinversus.tech/2026/10/06/osrec-004-robot-trajectory-planning-joint-space-cartesian-paths-time-scaling-velocity-acceleration-jerk/", "why_it_matters": "Provides the mathematical bridge between a geometric robot path and executable motion over time."},
    "via point (robotics)": {"source_title": "OSREC.004: Robot Trajectory Planning — Joint Space, Cartesian Paths, Time Scaling, Velocity, Acceleration, and Jerk", "source_url": "https://bitcoinversus.tech/2026/10/06/osrec-004-robot-trajectory-planning-joint-space-cartesian-paths-time-scaling-velocity-acceleration-jerk/", "why_it_matters": "Useful for shaping practical robot motion around fixtures and process constraints without unnecessary stops."},
    "minority-carrier injection": {"source_title": "OSSEC.004: Diode Current–Voltage Physics — Minority-Carrier Injection, Shockley Equation, Ideality Factor, and Temperature", "source_url": "https://bitcoinversus.tech/2026/10/06/ossec-004-diode-current-voltage-physics-minority-carrier-injection-shockley-equation-ideality-factor-temperature/", "why_it_matters": "Connects PN-junction electrostatics to the carrier transport that actually produces forward diode current."},
    "Shockley diode equation": {"source_title": "OSSEC.004: Diode Current–Voltage Physics — Minority-Carrier Injection, Shockley Equation, Ideality Factor, and Temperature", "source_url": "https://bitcoinversus.tech/2026/10/06/ossec-004-diode-current-voltage-physics-minority-carrier-injection-shockley-equation-ideality-factor-temperature/", "why_it_matters": "Core equation for understanding and approximating PN-junction diode current-voltage behavior."},
    "ideality factor": {"source_title": "OSSEC.004: Diode Current–Voltage Physics — Minority-Carrier Injection, Shockley Equation, Ideality Factor, and Temperature", "source_url": "https://bitcoinversus.tech/2026/10/06/ossec-004-diode-current-voltage-physics-minority-carrier-injection-shockley-equation-ideality-factor-temperature/", "why_it_matters": "Helps interpret why measured diode behavior departs from the simplest diffusion-current model."},
    "diffusion capacitance": {"source_title": "OSSEC.004: Diode Current–Voltage Physics — Minority-Carrier Injection, Shockley Equation, Ideality Factor, and Temperature", "source_url": "https://bitcoinversus.tech/2026/10/06/ossec-004-diode-current-voltage-physics-minority-carrier-injection-shockley-equation-ideality-factor-temperature/", "why_it_matters": "Links forward-bias charge storage to diode switching and small-signal behavior."},
    "mass flow controller (MFC)": {"source_title": "OSSTC.004: Semiconductor Gas Delivery Systems — MFCs, Regulators, Valves, Purge, and Interlocks", "source_url": "https://bitcoinversus.tech/2026/10/06/osstc-004-semiconductor-gas-delivery-systems-mfc-regulators-valves-purge-interlocks/", "why_it_matters": "Essential semiconductor-fab component for precise, repeatable process-gas dosing."},
    "valve manifold box (VMB)": {"source_title": "OSSTC.004: Semiconductor Gas Delivery Systems — MFCs, Regulators, Valves, Purge, and Interlocks", "source_url": "https://bitcoinversus.tech/2026/10/06/osstc-004-semiconductor-gas-delivery-systems-mfc-regulators-valves-purge-interlocks/", "why_it_matters": "Identifies a key gas-distribution and isolation component between facility supply and process tools."},
    "purge sequence (semiconductor gas)": {"source_title": "OSSTC.004: Semiconductor Gas Delivery Systems — MFCs, Regulators, Valves, Purge, and Interlocks", "source_url": "https://bitcoinversus.tech/2026/10/06/osstc-004-semiconductor-gas-delivery-systems-mfc-regulators-valves-purge-interlocks/", "why_it_matters": "Critical safety concept for clearing hazardous or contaminating gases before service and source changes."},
    "ANSI device number": {"source_title": "OSEEC.013: Protective Relaying Fundamentals — CTs, VTs, ANSI Device Numbers, Zones, and Trip Logic", "source_url": "https://bitcoinversus.tech/2026/10/06/oseec-013-protective-relaying-fundamentals-cts-vts-ansi-device-numbers-zones-trip-logic/", "why_it_matters": "Provides a vendor-independent shorthand for protection and control functions on electrical drawings."},
    "CT saturation": {"source_title": "OSEEC.013: Protective Relaying Fundamentals — CTs, VTs, ANSI Device Numbers, Zones, and Trip Logic", "source_url": "https://bitcoinversus.tech/2026/10/06/oseec-013-protective-relaying-fundamentals-cts-vts-ansi-device-numbers-zones-trip-logic/", "why_it_matters": "A protection-critical failure mode because distorted CT secondary current can change relay decisions during faults."},
    "active parameters (AI)": {"source_title": "Artificial Intelligence: Reflection AI’s Beam Puts 501B Parameters Behind a 23B-Active Open Model", "source_url": "https://bitcoinversus.tech/2026/10/06/artificial-intelligence-reflection-ai-beam-501b-23b-active-open-weight-model/", "why_it_matters": "Clarifies how sparse AI models can expose far more total capacity than they compute for each token."},
    "linear redriver": {"source_title": "Networking: Ciena Targets 200T AI Interconnects With 6.4T Optics and Up to 70% Lower Power", "source_url": "https://bitcoinversus.tech/2026/10/06/networking-ciena-6-4t-optics-200t-ai-interconnect-70-percent-lower-power/", "why_it_matters": "Useful data-center interconnect vocabulary for extending high-speed copper links without a full retimer."},
    "scale-across connectivity": {"source_title": "Networking: Ciena Targets 200T AI Interconnects With 6.4T Optics and Up to 70% Lower Power", "source_url": "https://bitcoinversus.tech/2026/10/06/networking-ciena-6-4t-optics-200t-ai-interconnect-70-percent-lower-power/", "why_it_matters": "Names the networking layer that links distributed AI compute across larger physical domains."},
}


def _literal_assignment(path, variable_name):
    source = path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == variable_name:
                    return ast.literal_eval(node.value)
    raise RuntimeError(f"Could not find {variable_name} in {path.name}")


_here = Path(__file__).resolve().parent
_base_terms = _literal_assignment(_here / BASE_LEXICON, "BitcoinTerminology")
_previous_terms = _literal_assignment(_here / PREVIOUS_EXTENSION, "LEXICON_62_TERMS")

_existing_terms = set(_base_terms) | set(_previous_terms)
_duplicates = sorted(_existing_terms.intersection(LEXICON_63_TERMS))
if _duplicates:
    raise RuntimeError("Lexicon63 contains existing terms: " + ", ".join(_duplicates))

BitcoinTerminology = dict(_base_terms)
BitcoinTerminology.update(_previous_terms)
BitcoinTerminology.update(LEXICON_63_TERMS)

# Version 64: verified technical lesson and engineering sources.
LEXICON_64_TERMS = {
    "wafer pre-alignment": "Establishing wafer center and angular orientation before transfer or processing; the two measurements are independent.",
    "wafer edge sensing": "Measuring the wafer perimeter during rotation, often optically, to estimate eccentricity and locate its orientation reference.",
    "wafer center offset": "Displacement between wafer center and a reference axis; opposing edge readings can estimate offset components.",
    "wafer notch detection": "Locating the intentional notch at the wafer perimeter to establish angular orientation; notch samples are excluded from circular centering fits.",
    "wafer eccentricity": "Offset between geometric wafer center and rotation axis, producing periodic variation in measured edge position.",
    "transfer length method (TLM)": "Characterization using contact pairs at different spacings. For uniform sheets and identical ohmic contacts, total resistance is 2Rc + Rsh L/W; slope and intercept separate sheet and contact resistance.",
    "contact transfer length": "Characteristic distance for current transfer between metal contact and semiconductor sheet; under a uniform model it is the square root of specific contact resistivity divided by sheet resistance.",
    "current crowding (contacts)": "Concentration of current density at portions of an electrical contact, often near its edge, affecting measured contact resistance.",
    "width-normalized contact resistance": "Resistance of one contact multiplied by its width, in units such as ohm-micrometers, enabling comparison across contact widths.",
    "hashboard tester validation": "Establishing that a compatible fixture, firmware, power and communication path produce expected reference results before interpreting a candidate board failure.",
    "reference hashboard": "Previously validated compatible board with documented expected responses, used to check a fixture with the same approved test profile.",
    "ASIC enumeration": "Discovery of communicating ASIC packages on a board; successful enumeration does not establish sustained hashing or full functional acceptance.",
    "test fixture fault": "Defect in the measurement system, such as its connection, configuration or supply, that may produce misleading results for an otherwise functional device.",
    "diagnostic repeatability": "Consistency of diagnostic outcomes under repeated comparable conditions; a success fraction does not establish universal measurement accuracy.",
    "single-turn absolute encoder": "Encoder reporting a unique position within one revolution, without necessarily recording complete revolutions.",
    "multi-turn absolute encoder": "Encoder reporting within-turn position and complete turns; retention methods vary by design.",
    "encoder quantization": "Discretization of continuous position into finite digital codes; an ideal b-bit single-turn encoder has 2^b codes and a nominal increment of 360/2^b degrees.",
    "retained turn count": "Stored or mechanically represented count of revolutions used to reconstruct multi-turn position; validity is separate from within-turn resolution.",
    "robot position validity": "Whether reported joint position and its reference relationship to the physical robot are trustworthy; resolution alone does not establish accuracy.",
    "performance counterset": "Windows collection of related performance metrics exposed by a provider, often with instances corresponding to measured entities.",
    "counter instance": "Specific process, device, adapter or other entity to which a counter sample belongs.",
    "cumulative event counter": "Running event total normally increasing until reset or wrap; a simple rate is count change divided by actual elapsed time.",
    "counter sampling window": "Elapsed interval over which samples are combined to estimate a rate; longer intervals can obscure brief spikes.",
    "time-weighted event rate": "Total event-count change divided by total elapsed time; unequal-duration interval rates cannot be averaged without weighting.",
    "counter wraparound": "Finite-width counter returning to its lower representable values after exceeding its maximum; rate calculations must account for wraps or reject invalid samples.",
    "Reed-Solomon code": "Block code over finite-field symbols. An RS(n,k) code contains n total and k information symbols; bounded-distance decoding corrects up to floor((n-k)/2) unknown symbol errors.",
    "RS(528,514)": "Reed-Solomon code with 528 total and 514 information symbols; 14 parity symbols permit correction of seven unknown symbol errors.",
    "RS(544,514)": "Reed-Solomon code with 544 total and 514 information symbols; 30 parity symbols permit correction of fifteen unknown symbol errors.",
    "corrected codeword": "Received codeword successfully recovered by a decoder within its supported error-correction capability.",
    "uncorrectable codeword": "Codeword the receiver cannot reliably recover; its rate over a known interval is more informative than a cumulative count alone.",
    "FEC coding overhead": "Redundant parity relative to information symbols: (n-k)/k for an RS(n,k) code; distinct from complete physical-layer overhead.",
    "symbol error": "Corruption of a coded symbol; several erroneous bits in one Reed-Solomon symbol count as one symbol error.",
    "differential pressure transmitter": "Instrument reporting pressure difference between two sensing points, often mapped onto an analog output.",
    "lower range value (LRV)": "Configured process value corresponding to low end of transmitter output range, typically 4 mA in a linear current loop.",
    "upper range value (URV)": "Configured process value corresponding to high end of transmitter output range, typically 20 mA.",
    "4–20 mA scaling": "Mapping current to engineering units: value = LRV + (I-4)/16 × (URV-LRV), with I in milliamps for a linear transmitter.",
    "transmitter span mismatch": "Disagreement between configured measurement span and receiving system scaling, which can produce incorrect displayed engineering values.",
    "pressure sensing taps": "Locations where pressures are sampled; differential pressure across a filter is not necessarily equivalent to differential pressure between supply and return headers.",
    "pump affinity laws": "For a fixed impeller and similar operating points, flow scales with speed, head with speed squared and shaft power approximately with speed cubed at similar efficiency.",
    "pump operating point": "Intersection of pump head-flow characteristic and system resistance curve for the specified operating condition.",
    "hydraulic power": "Rate of energy imparted to fluid; for incompressible flow through a pump it is approximately pressure rise multiplied by volumetric flow, excluding pump losses.",
    "differential-pressure reset": "Adjusting a pressure setpoint according to cooling demand or valve conditions to reduce unnecessary pumping while preserving required flow.",
    "system resistance curve": "Relationship between flow and required pump head; fixed turbulent friction commonly scales approximately with flow squared.",
    "single-producer single-consumer ring buffer (SPSC)": "Bounded circular FIFO with one producer advancing write index and one consumer advancing read index; safe concurrent use requires appropriate synchronization.",
    "ring buffer reserved slot": "One unused array position distinguishing full from empty in a circular FIFO; an N-slot array then holds N-1 items.",
    "acquire-release memory ordering": "Atomic ordering in which release publication synchronizes with a corresponding acquire observation, making preceding writes visible to the reader.",
    "atomic index publication": "Publishing a queue position through an atomic operation after writing its item so a synchronized consumer does not read incompletely initialized data.",
    "ring buffer backpressure": "Mechanism for slowing or signaling the producer when a bounded queue approaches capacity; alternatives such as dropping events require explicit policy.",
    "ring buffer mask wraparound": "Using index AND (N-1) to wrap a circular index only when array size N is a power of two.",
    "silicon photonics": "Integration of optical components on a silicon-based material platform to guide, modulate, detect or route light.",
    "photonic integrated circuit (PIC)": "Chip integrating optical components such as waveguides, modulators, resonators and detectors to process or transmit optical signals.",
    "silicon-on-insulator waveguide": "Optical guide formed in a silicon layer separated from substrate by an insulator; refractive-index contrast confines the optical mode.",
    "optical ring resonator": "Closed-loop optical waveguide supporting wavelength-selective resonance, useful in filters and modulators.",
    "energy per bit (J/bit)": "Energy consumed per transmitted or processed bit within a stated system boundary.",
    "ASIC voltage domain": "Group of semiconductor packages sharing a supply arrangement; domain voltage need not be independently adjustable for each package.",
    "packages per voltage domain": "Count of physical ASIC packages sharing a power-supply domain, dependent on board design and revision.",
    "per-ASIC frequency control": "Adjustment of individual ASIC clock frequency where hardware and firmware permit; independent clocks do not imply independent voltage.",
    "break-even mining efficiency": "Maximum J/TH at which modeled revenue covers specified energy or hosting charges. At constant 1 PH/s, divide net daily hashprice by 24 and the per-kWh rate; capital costs are excluded unless separately modeled.",
    "constant-hashrate normalization": "Comparing hardware at equal computational throughput so changes in energy intensity map directly to changes in electrical input and energy cost.",
    "Stratum over TLS": "Mining job and share traffic transported through TLS; encryption and authenticated pool identity are separate requirements.",
    "mining pool service identity": "Expected identity of a pool endpoint, checked against authenticated credentials such as an appropriate server certificate.",
    "asynchronous share persistence": "Writing accepted mining shares through a separate worker instead of blocking a connection handler on each write; storage throughput still constrains the system.",
    "share storage migration": "Changing the on-disk format or schema of pool share records between software versions; rollback may require restoring a compatible pre-upgrade backup.",
    "peer-validated sharechain": "Distributed chain of mining-share records independently checked by participating nodes; distinct from centrally operated pool share accounting.",
    "technological valuation (PEI)": "Proposed research framework scaling a market-price anchor by computational power growth and inverse energy-intensity progression; not an established fair-value measure.",
    "intrinsic technological progression (PEI)": "Measured change in computational throughput and energy per unit computation, distinct from observed market-price movement.",
    "non-kinetic power projection (Bitcoin)": "Proposed interpretation of proof-of-work as imposing computational and resource costs without direct kinetic force; a theoretical framing rather than a consensus definition.",
    "four-year physical price (PEI)": "Minimum observed market price in a declared complete 48-calendar-month selection window, using a consistent price convention; the model anchor, not physical production cost.",
    "four-year relative price (PEI)": "Model-implied R4 = Pphysical,4(W) × H(t1)/H(t0) × J(t0)/J(t1), where endpoints are 48 calendar months apart and H and J are consistently measured throughput and energy intensity."
}
LEXICON_64_METADATA = {
    "wafer pre-alignment": {
        "source_title": "OSSTC.023: Wafer Pre-Alignment",
        "source_url": "https://bitcoinversus.tech/2026/12/04/osstc-023-wafer-prealignment-edge-sensing-center-offset-notch-detection/",
        "category": "Semiconductor manufacturing"
    },
    "wafer edge sensing": {
        "source_title": "OSSTC.023: Wafer Pre-Alignment",
        "source_url": "https://bitcoinversus.tech/2026/12/04/osstc-023-wafer-prealignment-edge-sensing-center-offset-notch-detection/",
        "category": "Semiconductor manufacturing"
    },
    "wafer center offset": {
        "source_title": "OSSTC.023: Wafer Pre-Alignment",
        "source_url": "https://bitcoinversus.tech/2026/12/04/osstc-023-wafer-prealignment-edge-sensing-center-offset-notch-detection/",
        "category": "Semiconductor manufacturing"
    },
    "wafer notch detection": {
        "source_title": "OSSTC.023: Wafer Pre-Alignment",
        "source_url": "https://bitcoinversus.tech/2026/12/04/osstc-023-wafer-prealignment-edge-sensing-center-offset-notch-detection/",
        "category": "Semiconductor manufacturing"
    },
    "wafer eccentricity": {
        "source_title": "OSSTC.023: Wafer Pre-Alignment",
        "source_url": "https://bitcoinversus.tech/2026/12/04/osstc-023-wafer-prealignment-edge-sensing-center-offset-notch-detection/",
        "category": "Semiconductor manufacturing"
    },
    "transfer length method (TLM)": {
        "source_title": "OSSEC.020: Semiconductor Contact Resistance and Transfer Length Method",
        "source_url": "https://bitcoinversus.tech/2026/12/04/ossec-020-semiconductor-contact-resistance-transfer-length-method-tlm/",
        "category": "Semiconductor engineering"
    },
    "contact transfer length": {
        "source_title": "OSSEC.020: Semiconductor Contact Resistance and Transfer Length Method",
        "source_url": "https://bitcoinversus.tech/2026/12/04/ossec-020-semiconductor-contact-resistance-transfer-length-method-tlm/",
        "category": "Semiconductor engineering"
    },
    "current crowding (contacts)": {
        "source_title": "OSSEC.020: Semiconductor Contact Resistance and Transfer Length Method",
        "source_url": "https://bitcoinversus.tech/2026/12/04/ossec-020-semiconductor-contact-resistance-transfer-length-method-tlm/",
        "category": "Semiconductor engineering"
    },
    "width-normalized contact resistance": {
        "source_title": "OSSEC.020: Semiconductor Contact Resistance and Transfer Length Method",
        "source_url": "https://bitcoinversus.tech/2026/12/04/ossec-020-semiconductor-contact-resistance-transfer-length-method-tlm/",
        "category": "Semiconductor engineering"
    },
    "hashboard tester validation": {
        "source_title": "OSHRE.013: Validating a Hashboard Tester",
        "source_url": "https://bitcoinversus.tech/2026/12/04/oshre-013-hashboard-tester-validation-reference-board/",
        "category": "Hashboard repair"
    },
    "reference hashboard": {
        "source_title": "OSHRE.013: Validating a Hashboard Tester",
        "source_url": "https://bitcoinversus.tech/2026/12/04/oshre-013-hashboard-tester-validation-reference-board/",
        "category": "Hashboard repair"
    },
    "ASIC enumeration": {
        "source_title": "OSHRE.013: Validating a Hashboard Tester",
        "source_url": "https://bitcoinversus.tech/2026/12/04/oshre-013-hashboard-tester-validation-reference-board/",
        "category": "Hashboard repair"
    },
    "test fixture fault": {
        "source_title": "OSHRE.013: Validating a Hashboard Tester",
        "source_url": "https://bitcoinversus.tech/2026/12/04/oshre-013-hashboard-tester-validation-reference-board/",
        "category": "Hashboard repair"
    },
    "diagnostic repeatability": {
        "source_title": "OSHRE.013: Validating a Hashboard Tester",
        "source_url": "https://bitcoinversus.tech/2026/12/04/oshre-013-hashboard-tester-validation-reference-board/",
        "category": "Hashboard repair"
    },
    "single-turn absolute encoder": {
        "source_title": "OSRTC.020: Robot Encoder Feedback",
        "source_url": "https://bitcoinversus.tech/2026/12/04/osrtc-020-robot-encoder-feedback-resolution-turn-counts-position-validity/",
        "category": "Robotics"
    },
    "multi-turn absolute encoder": {
        "source_title": "OSRTC.020: Robot Encoder Feedback",
        "source_url": "https://bitcoinversus.tech/2026/12/04/osrtc-020-robot-encoder-feedback-resolution-turn-counts-position-validity/",
        "category": "Robotics"
    },
    "encoder quantization": {
        "source_title": "OSRTC.020: Robot Encoder Feedback",
        "source_url": "https://bitcoinversus.tech/2026/12/04/osrtc-020-robot-encoder-feedback-resolution-turn-counts-position-validity/",
        "category": "Robotics"
    },
    "retained turn count": {
        "source_title": "OSRTC.020: Robot Encoder Feedback",
        "source_url": "https://bitcoinversus.tech/2026/12/04/osrtc-020-robot-encoder-feedback-resolution-turn-counts-position-validity/",
        "category": "Robotics"
    },
    "robot position validity": {
        "source_title": "OSRTC.020: Robot Encoder Feedback",
        "source_url": "https://bitcoinversus.tech/2026/12/04/osrtc-020-robot-encoder-feedback-resolution-turn-counts-position-validity/",
        "category": "Robotics"
    },
    "performance counterset": {
        "source_title": "OSITC.020: Reading Windows Performance Counters",
        "source_url": "https://bitcoinversus.tech/2026/12/04/ositc-020-windows-performance-counters-sample-windows/",
        "category": "Systems monitoring"
    },
    "counter instance": {
        "source_title": "OSITC.020: Reading Windows Performance Counters",
        "source_url": "https://bitcoinversus.tech/2026/12/04/ositc-020-windows-performance-counters-sample-windows/",
        "category": "Systems monitoring"
    },
    "cumulative event counter": {
        "source_title": "OSITC.020: Reading Windows Performance Counters",
        "source_url": "https://bitcoinversus.tech/2026/12/04/ositc-020-windows-performance-counters-sample-windows/",
        "category": "Systems monitoring"
    },
    "counter sampling window": {
        "source_title": "OSITC.020: Reading Windows Performance Counters",
        "source_url": "https://bitcoinversus.tech/2026/12/04/ositc-020-windows-performance-counters-sample-windows/",
        "category": "Systems monitoring"
    },
    "time-weighted event rate": {
        "source_title": "OSITC.020: Reading Windows Performance Counters",
        "source_url": "https://bitcoinversus.tech/2026/12/04/ositc-020-windows-performance-counters-sample-windows/",
        "category": "Systems monitoring"
    },
    "counter wraparound": {
        "source_title": "OSITC.020: Reading Windows Performance Counters",
        "source_url": "https://bitcoinversus.tech/2026/12/04/ositc-020-windows-performance-counters-sample-windows/",
        "category": "Systems monitoring"
    },
    "Reed-Solomon code": {
        "source_title": "Why High-Speed Ethernet Uses Forward Error Correction",
        "source_url": "https://bitcoinversus.tech/2026/12/04/high-speed-ethernet-forward-error-correction-reed-solomon-explained/",
        "category": "Networking"
    },
    "RS(528,514)": {
        "source_title": "Why High-Speed Ethernet Uses Forward Error Correction",
        "source_url": "https://bitcoinversus.tech/2026/12/04/high-speed-ethernet-forward-error-correction-reed-solomon-explained/",
        "category": "Networking"
    },
    "RS(544,514)": {
        "source_title": "Why High-Speed Ethernet Uses Forward Error Correction",
        "source_url": "https://bitcoinversus.tech/2026/12/04/high-speed-ethernet-forward-error-correction-reed-solomon-explained/",
        "category": "Networking"
    },
    "corrected codeword": {
        "source_title": "Why High-Speed Ethernet Uses Forward Error Correction",
        "source_url": "https://bitcoinversus.tech/2026/12/04/high-speed-ethernet-forward-error-correction-reed-solomon-explained/",
        "category": "Networking"
    },
    "uncorrectable codeword": {
        "source_title": "Why High-Speed Ethernet Uses Forward Error Correction",
        "source_url": "https://bitcoinversus.tech/2026/12/04/high-speed-ethernet-forward-error-correction-reed-solomon-explained/",
        "category": "Networking"
    },
    "FEC coding overhead": {
        "source_title": "Why High-Speed Ethernet Uses Forward Error Correction",
        "source_url": "https://bitcoinversus.tech/2026/12/04/high-speed-ethernet-forward-error-correction-reed-solomon-explained/",
        "category": "Networking"
    },
    "symbol error": {
        "source_title": "Why High-Speed Ethernet Uses Forward Error Correction",
        "source_url": "https://bitcoinversus.tech/2026/12/04/high-speed-ethernet-forward-error-correction-reed-solomon-explained/",
        "category": "Networking"
    },
    "differential pressure transmitter": {
        "source_title": "OSDCTC.024: Tracing Differential-Pressure Readings from CDU to BMS",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osdctc-024-differential-pressure-scaling-cdu-bms/",
        "category": "Data centers"
    },
    "lower range value (LRV)": {
        "source_title": "OSDCTC.024: Tracing Differential-Pressure Readings from CDU to BMS",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osdctc-024-differential-pressure-scaling-cdu-bms/",
        "category": "Data centers"
    },
    "upper range value (URV)": {
        "source_title": "OSDCTC.024: Tracing Differential-Pressure Readings from CDU to BMS",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osdctc-024-differential-pressure-scaling-cdu-bms/",
        "category": "Data centers"
    },
    "4–20 mA scaling": {
        "source_title": "OSDCTC.024: Tracing Differential-Pressure Readings from CDU to BMS",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osdctc-024-differential-pressure-scaling-cdu-bms/",
        "category": "Data centers"
    },
    "transmitter span mismatch": {
        "source_title": "OSDCTC.024: Tracing Differential-Pressure Readings from CDU to BMS",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osdctc-024-differential-pressure-scaling-cdu-bms/",
        "category": "Data centers"
    },
    "pressure sensing taps": {
        "source_title": "OSDCTC.024: Tracing Differential-Pressure Readings from CDU to BMS",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osdctc-024-differential-pressure-scaling-cdu-bms/",
        "category": "Data centers"
    },
    "pump affinity laws": {
        "source_title": "OSDCEC.020: Variable-Speed Pump Engineering",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osdcec-020-variable-speed-pump-engineering-affinity-laws-differential-pressure/",
        "category": "Mechanical engineering"
    },
    "pump operating point": {
        "source_title": "OSDCEC.020: Variable-Speed Pump Engineering",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osdcec-020-variable-speed-pump-engineering-affinity-laws-differential-pressure/",
        "category": "Mechanical engineering"
    },
    "hydraulic power": {
        "source_title": "OSDCEC.020: Variable-Speed Pump Engineering",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osdcec-020-variable-speed-pump-engineering-affinity-laws-differential-pressure/",
        "category": "Mechanical engineering"
    },
    "differential-pressure reset": {
        "source_title": "OSDCEC.020: Variable-Speed Pump Engineering",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osdcec-020-variable-speed-pump-engineering-affinity-laws-differential-pressure/",
        "category": "Mechanical engineering"
    },
    "system resistance curve": {
        "source_title": "OSDCEC.020: Variable-Speed Pump Engineering",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osdcec-020-variable-speed-pump-engineering-affinity-laws-differential-pressure/",
        "category": "Mechanical engineering"
    },
    "single-producer single-consumer ring buffer (SPSC)": {
        "source_title": "OSFEC.020: Single-Producer Single-Consumer Ring Buffers",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osfec-020-spsc-ring-buffers-atomic-indices-memory-ordering-backpressure/",
        "category": "Firmware engineering"
    },
    "ring buffer reserved slot": {
        "source_title": "OSFEC.020: Single-Producer Single-Consumer Ring Buffers",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osfec-020-spsc-ring-buffers-atomic-indices-memory-ordering-backpressure/",
        "category": "Firmware engineering"
    },
    "acquire-release memory ordering": {
        "source_title": "OSFEC.020: Single-Producer Single-Consumer Ring Buffers",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osfec-020-spsc-ring-buffers-atomic-indices-memory-ordering-backpressure/",
        "category": "Firmware engineering"
    },
    "atomic index publication": {
        "source_title": "OSFEC.020: Single-Producer Single-Consumer Ring Buffers",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osfec-020-spsc-ring-buffers-atomic-indices-memory-ordering-backpressure/",
        "category": "Firmware engineering"
    },
    "ring buffer backpressure": {
        "source_title": "OSFEC.020: Single-Producer Single-Consumer Ring Buffers",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osfec-020-spsc-ring-buffers-atomic-indices-memory-ordering-backpressure/",
        "category": "Firmware engineering"
    },
    "ring buffer mask wraparound": {
        "source_title": "OSFEC.020: Single-Producer Single-Consumer Ring Buffers",
        "source_url": "https://bitcoinversus.tech/2026/12/03/osfec-020-spsc-ring-buffers-atomic-indices-memory-ordering-backpressure/",
        "category": "Firmware engineering"
    },
    "silicon photonics": {
        "source_title": "Richard Soref Explains How Silicon Photonics Extends Semiconductor Electronics",
        "source_url": "https://bitcoinversus.tech/2026/12/04/richard-soref-silicon-photonics-semiconductor-electronics/",
        "category": "Photonics"
    },
    "photonic integrated circuit (PIC)": {
        "source_title": "Richard Soref Explains How Silicon Photonics Extends Semiconductor Electronics",
        "source_url": "https://bitcoinversus.tech/2026/12/04/richard-soref-silicon-photonics-semiconductor-electronics/",
        "category": "Photonics"
    },
    "silicon-on-insulator waveguide": {
        "source_title": "Richard Soref Explains How Silicon Photonics Extends Semiconductor Electronics",
        "source_url": "https://bitcoinversus.tech/2026/12/04/richard-soref-silicon-photonics-semiconductor-electronics/",
        "category": "Photonics"
    },
    "optical ring resonator": {
        "source_title": "Richard Soref Explains How Silicon Photonics Extends Semiconductor Electronics",
        "source_url": "https://bitcoinversus.tech/2026/12/04/richard-soref-silicon-photonics-semiconductor-electronics/",
        "category": "Photonics"
    },
    "energy per bit (J/bit)": {
        "source_title": "Richard Soref Explains How Silicon Photonics Extends Semiconductor Electronics",
        "source_url": "https://bitcoinversus.tech/2026/12/04/richard-soref-silicon-photonics-semiconductor-electronics/",
        "category": "Photonics"
    },
    "ASIC voltage domain": {
        "source_title": "D-Central’s Mining Reference Highlights ASIC Voltage Domains",
        "source_url": "https://bitcoinversus.tech/2026/12/04/d-central-mining-facts-canon-asic-voltage-domains-s19-s21-december-2026/",
        "category": "ASIC engineering"
    },
    "packages per voltage domain": {
        "source_title": "D-Central’s Mining Reference Highlights ASIC Voltage Domains",
        "source_url": "https://bitcoinversus.tech/2026/12/04/d-central-mining-facts-canon-asic-voltage-domains-s19-s21-december-2026/",
        "category": "ASIC engineering"
    },
    "per-ASIC frequency control": {
        "source_title": "D-Central’s Mining Reference Highlights ASIC Voltage Domains",
        "source_url": "https://bitcoinversus.tech/2026/12/04/d-central-mining-facts-canon-asic-voltage-domains-s19-s21-december-2026/",
        "category": "ASIC engineering"
    },
    "break-even mining efficiency": {
        "source_title": "Bitcoin Mining’s Break-Even Efficiency Ceiling",
        "source_url": "https://bitcoinversus.tech/2026/12/04/bitcoin-mining-break-even-efficiency-15-46-jth-november-2026/",
        "category": "Bitcoin mining"
    },
    "constant-hashrate normalization": {
        "source_title": "Bitcoin Mining’s Break-Even Efficiency Ceiling",
        "source_url": "https://bitcoinversus.tech/2026/12/04/bitcoin-mining-break-even-efficiency-15-46-jth-november-2026/",
        "category": "Bitcoin mining"
    },
    "Stratum over TLS": {
        "source_title": "ForgeOS Stratum TLS Fixes",
        "source_url": "https://bitcoinversus.tech/2026/12/04/forgeos-1-8-1-bitforge-nano-stratum-tls-fixes/",
        "category": "Mining networking"
    },
    "mining pool service identity": {
        "source_title": "ForgeOS Stratum TLS Fixes",
        "source_url": "https://bitcoinversus.tech/2026/12/04/forgeos-1-8-1-bitforge-nano-stratum-tls-fixes/",
        "category": "Mining networking"
    },
    "asynchronous share persistence": {
        "source_title": "Hydrapool Moves Share Writes Off Miner Connections",
        "source_url": "https://bitcoinversus.tech/2026/12/04/hydrapool-2-7-0-linux-bitcoin-mining-share-storage-migration/",
        "category": "Mining software"
    },
    "share storage migration": {
        "source_title": "Hydrapool Moves Share Writes Off Miner Connections",
        "source_url": "https://bitcoinversus.tech/2026/12/04/hydrapool-2-7-0-linux-bitcoin-mining-share-storage-migration/",
        "category": "Mining software"
    },
    "peer-validated sharechain": {
        "source_title": "Hydrapool Moves Share Writes Off Miner Connections",
        "source_url": "https://bitcoinversus.tech/2026/12/04/hydrapool-2-7-0-linux-bitcoin-mining-share-storage-migration/",
        "category": "Mining software"
    },
    "technological valuation (PEI)": {
        "source_title": "Power Efficiency Theory: Bitcoin Should Be Valued Differently",
        "source_url": "https://bitcoinversus.tech/2026/12/04/power-efficiency-theory-bitcoin-should-be-valued-differently/",
        "category": "Power Efficiency Theory"
    },
    "intrinsic technological progression (PEI)": {
        "source_title": "Power Efficiency Theory: Bitcoin Should Be Valued Differently",
        "source_url": "https://bitcoinversus.tech/2026/12/04/power-efficiency-theory-bitcoin-should-be-valued-differently/",
        "category": "Power Efficiency Theory"
    },
    "non-kinetic power projection (Bitcoin)": {
        "source_title": "Power Efficiency Theory: Bitcoin Power Projection",
        "source_url": "https://bitcoinversus.tech/2026/12/03/bitcoin-power-projection-new-form-of-measurement/",
        "category": "Power Efficiency Theory"
    },
    "four-year physical price (PEI)": {
        "source_title": "Power Efficiency Theory: Bitcoin Power Projection",
        "source_url": "https://bitcoinversus.tech/2026/12/03/bitcoin-power-projection-new-form-of-measurement/",
        "category": "Power Efficiency Theory"
    },
    "four-year relative price (PEI)": {
        "source_title": "Power Efficiency Theory: Bitcoin Power Projection",
        "source_url": "https://bitcoinversus.tech/2026/12/03/bitcoin-power-projection-new-form-of-measurement/",
        "category": "Power Efficiency Theory"
    }
}

# Preserve earlier versions; normalized duplicates are excluded rather than overwritten.
import unicodedata

def _term_key(value):
    return "".join(c for c in unicodedata.normalize("NFKC", value).casefold() if c.isalnum())

_seen_64 = {_term_key(term) for term in BitcoinTerminology}
LEXICON_64_SKIPPED = []
for _term, _definition in LEXICON_64_TERMS.items():
    _key = _term_key(_term)
    if not _key or _key in _seen_64:
        LEXICON_64_SKIPPED.append(_term)
        continue
    BitcoinTerminology[_term] = _definition
    _seen_64.add(_key)

LEXICON_64_ADDED = len(LEXICON_64_TERMS) - len(LEXICON_64_SKIPPED)



def normalize(text):
    return re.sub(r"[^\w\s]", "", text.casefold()).strip()


def extract_aliases(term):
    aliases = [term]
    aliases.extend(re.findall(r"\((.*?)\)", term))
    return aliases


# Precompute normalized aliases once instead of rebuilding them on every keypress.
SEARCH_INDEX = []
NORMALIZED_LOOKUP = {}
for _term in BitcoinTerminology:
    if not _term.strip():
        continue
    _aliases = tuple(filter(None, (normalize(alias) for alias in extract_aliases(_term))))
    SEARCH_INDEX.append((_term, _aliases))
    NORMALIZED_LOOKUP.setdefault(normalize(_term), _term)

NORMALIZED_KEYS = tuple(NORMALIZED_LOOKUP)

# -----------------------------------------------------------------------------
# WINDOW + THEME
# -----------------------------------------------------------------------------
root = tk.Tk()
root.title("The Lexicon — v64")
root.geometry("760x620")
root.minsize(620, 480)
root.configure(bg="#0b0b0b")

BG = "#0b0b0b"
PANEL = "#141414"
FIELD = "#1b1b1b"
TEXT = "#eeeeee"
MUTED = "#8f8f8f"
GREEN = "#39ff14"
BORDER = "#2a2a2a"

style = ttk.Style()
try:
    style.theme_use("clam")
except tk.TclError:
    pass

style.configure(
    "Lexicon.TEntry",
    fieldbackground=FIELD,
    foreground=TEXT,
    insertcolor=GREEN,
    bordercolor=BORDER,
    lightcolor=BORDER,
    darkcolor=BORDER,
    padding=(12, 10),
    font=("Helvetica", 14),
)
style.map("Lexicon.TEntry", bordercolor=[("focus", GREEN)])

entry_var = tk.StringVar()
suggestions = tk.StringVar(value=[])
status_var = tk.StringVar(value="Type a term, acronym, or alias")
term_title_var = tk.StringVar(value="Definition")

# -----------------------------------------------------------------------------
# SEARCH + DEFINITION LOGIC
# -----------------------------------------------------------------------------
def set_definition(term=None, message=None):
    definition_box.config(state="normal")
    definition_box.delete("1.0", tk.END)
    if term and term in BitcoinTerminology:
        term_title_var.set(term)
        definition_box.insert("1.0", BitcoinTerminology[term])
        source = LEXICON_64_METADATA.get(term) if term not in LEXICON_64_SKIPPED else None
        if source:
            definition_box.insert(tk.END, "\n\nCategory: " + source["category"] + "\nSource: " + source["source_title"] + "\n" + source["source_url"])
    else:
        term_title_var.set("Definition")
        definition_box.insert("1.0", message or "Select a result to read its definition.")
    definition_box.config(state="disabled")
    definition_box.yview_moveto(0)


def ranked_matches(search):
    ranked = []
    for term, aliases in SEARCH_INDEX:
        best = None
        for alias in aliases:
            if search == alias:
                best = 0
                break
            if alias.startswith(search):
                best = 1 if best is None else min(best, 1)
            elif any(word.startswith(search) for word in alias.split()):
                best = 2 if best is None else min(best, 2)
            elif search in alias:
                best = 3 if best is None else min(best, 3)
        if best is not None:
            ranked.append((best, len(normalize(term)), term.casefold(), term))
    ranked.sort()
    return [item[3] for item in ranked]


def update_suggestions(*_args):
    raw = entry_var.get().strip()
    search = normalize(raw)

    if not search:
        suggestions.set([])
        status_var.set("Type a term, acronym, or alias")
        set_definition(message="Select a result to read its definition.")
        return

    if raw.startswith('"') and raw.endswith('"'):
        exact = normalize(raw.strip('"'))
        term = NORMALIZED_LOOKUP.get(exact)
        results = [term] if term else []
    else:
        results = ranked_matches(search)

    if not results:
        close = difflib.get_close_matches(search, NORMALIZED_KEYS, n=8, cutoff=0.35)
        results = [NORMALIZED_LOOKUP[key] for key in close]

    if results:
        visible = results[:40]
        suggestions.set(visible)
        if len(results) > len(visible):
            status_var.set(f"Showing {len(visible)} of {len(results)} matches")
        else:
            status_var.set(f"{len(results)} match{'es' if len(results) != 1 else ''}")

        exact_term = NORMALIZED_LOOKUP.get(search)
        if exact_term:
            set_definition(term=exact_term)
    else:
        suggestions.set(["No matches found"])
        status_var.set("No matches found")
        set_definition(message="No definition matched that search.")


def choose_term(term):
    if not term or term == "No matches found":
        return
    entry_var.set(term)
    set_definition(term=term)
    status_var.set("Exact term")


def on_select(_event=None):
    selection = listbox.curselection()
    if selection:
        choose_term(listbox.get(selection[0]))
    return "break"


def on_enter(_event=None):
    selection = listbox.curselection()
    if selection:
        choose_term(listbox.get(selection[0]))
    elif listbox.size() > 0:
        choose_term(listbox.get(0))
    else:
        exact_term = NORMALIZED_LOOKUP.get(normalize(entry_var.get()))
        if exact_term:
            choose_term(exact_term)
    return "break"


def focus_listbox(_event=None):
    if listbox.size() > 0 and listbox.get(0) != "No matches found":
        listbox.focus_set()
        listbox.selection_clear(0, tk.END)
        listbox.selection_set(0)
        listbox.activate(0)
        set_definition(term=listbox.get(0))
    return "break"


def clear_suggestions(_event=None):
    suggestions.set([])
    status_var.set("Suggestions hidden — keep typing or press Ctrl+L")
    return "break"

# -----------------------------------------------------------------------------
# LAYOUT
# -----------------------------------------------------------------------------
main = tk.Frame(root, bg=BG, padx=24, pady=22)
main.pack(fill=tk.BOTH, expand=True)
main.grid_columnconfigure(0, weight=1)
main.grid_rowconfigure(4, weight=1)

header = tk.Frame(main, bg=BG)
header.grid(row=0, column=0, sticky="ew", pady=(0, 18))
header.grid_columnconfigure(0, weight=1)

tk.Label(
    header,
    text="THE LEXICON",
    bg=BG,
    fg=GREEN,
    font=("Helvetica", 24, "bold"),
    anchor="w",
).grid(row=0, column=0, sticky="w")

tk.Label(
    header,
    text=f"Technical reference  •  {len(BitcoinTerminology):,} terms",
    bg=BG,
    fg=MUTED,
    font=("Helvetica", 10),
    anchor="w",
).grid(row=1, column=0, sticky="w", pady=(4, 0))

search_header = tk.Frame(main, bg=BG)
search_header.grid(row=1, column=0, sticky="ew")
search_header.grid_columnconfigure(0, weight=1)

tk.Label(
    search_header,
    text="SEARCH",
    bg=BG,
    fg=TEXT,
    font=("Helvetica", 10, "bold"),
).grid(row=0, column=0, sticky="w")

tk.Label(
    search_header,
    textvariable=status_var,
    bg=BG,
    fg=MUTED,
    font=("Helvetica", 9),
).grid(row=0, column=1, sticky="e")

entry = ttk.Entry(main, textvariable=entry_var, style="Lexicon.TEntry")
entry.grid(row=2, column=0, sticky="ew", pady=(7, 10))

results_panel = tk.Frame(main, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
results_panel.grid(row=3, column=0, sticky="ew", pady=(0, 14))
results_panel.grid_columnconfigure(0, weight=1)

results_scroll = tk.Scrollbar(results_panel, orient=tk.VERTICAL)
results_scroll.grid(row=0, column=1, sticky="ns")

listbox = tk.Listbox(
    results_panel,
    listvariable=suggestions,
    height=7,
    bg=PANEL,
    fg=TEXT,
    selectbackground="#244d20",
    selectforeground=GREEN,
    activestyle="none",
    highlightthickness=0,
    borderwidth=0,
    relief="flat",
    font=("Helvetica", 12),
    yscrollcommand=results_scroll.set,
    exportselection=False,
)
listbox.grid(row=0, column=0, sticky="ew", padx=6, pady=6)
results_scroll.config(command=listbox.yview)

definition_panel = tk.Frame(main, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
definition_panel.grid(row=4, column=0, sticky="nsew")
definition_panel.grid_columnconfigure(0, weight=1)
definition_panel.grid_rowconfigure(1, weight=1)

tk.Label(
    definition_panel,
    textvariable=term_title_var,
    bg=PANEL,
    fg=GREEN,
    font=("Helvetica", 15, "bold"),
    anchor="w",
).grid(row=0, column=0, sticky="ew", padx=16, pady=(14, 8))

definition_scroll = tk.Scrollbar(definition_panel, orient=tk.VERTICAL)
definition_scroll.grid(row=1, column=1, sticky="ns", pady=(0, 12))

definition_box = tk.Text(
    definition_panel,
    wrap=tk.WORD,
    bg=PANEL,
    fg=TEXT,
    insertbackground=GREEN,
    yscrollcommand=definition_scroll.set,
    font=("Helvetica", 13),
    padx=16,
    pady=8,
    spacing1=2,
    spacing3=5,
    relief="flat",
    borderwidth=0,
    highlightthickness=0,
)
definition_box.grid(row=1, column=0, sticky="nsew", padx=(0, 2), pady=(0, 12))
definition_scroll.config(command=definition_box.yview)
definition_box.config(state="disabled")

footer = tk.Label(
    main,
    text="Enter opens a result  •  ↓ moves to matches  •  Ctrl+L focuses search  •  Ctrl+Q quits",
    bg=BG,
    fg=MUTED,
    font=("Helvetica", 9),
    anchor="w",
)
footer.grid(row=5, column=0, sticky="ew", pady=(10, 0))

entry.bind("<Return>", on_enter)
entry.bind("<Down>", focus_listbox)
entry.bind("<Escape>", clear_suggestions)
listbox.bind("<<ListboxSelect>>", on_select)
listbox.bind("<Return>", on_select)
listbox.bind("<Escape>", lambda _e: entry.focus_set())
root.bind("<Control-l>", lambda _e: (entry.focus_set(), entry.select_range(0, tk.END)))
root.bind("<Control-q>", lambda _e: root.destroy())
entry_var.trace_add("write", update_suggestions)

set_definition(message="Select a result to read its definition.")
entry.focus_set()
root.mainloop()
