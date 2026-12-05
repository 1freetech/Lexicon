"""The Lexicon - Version 66

Foundations of electricity, matter, work and energy. Preserves versions 61–65.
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

# Version 65: electrical engineering foundations, with article provenance.
LEXICON_65_TERMS = {
    "electric charge": "Physical property responsible for electromagnetic interactions, measured in coulombs (C); one ampere represents one coulomb per second.",
    "electric current": "Rate of net electric charge flow through a cross-section, I = dQ/dt, measured in amperes (A).",
    "electrical resistance": "Ratio of voltage to current for an ohmic element, measured in ohms; resistance dissipates electrical energy rather than storing it ideally.",
    "coulomb (C)": "SI unit of electric charge, equal to one ampere-second.",
    "ohm (Ω)": "SI unit of electrical resistance, equal to one volt per ampere.",
    "volt (V)": "SI unit of electric potential difference, equal to one joule per coulomb.",
    "Ohm's law": "For an ohmic element under unchanged physical conditions, voltage equals current times resistance: V = IR.",
    "voltage drop": "Potential difference across an element or path in the direction of conventional current through a passive resistance; for an ohmic element Vdrop = IR.",
    "Joule heating": "Conversion of electrical energy into heat in a resistive element; instantaneous power is I²R, or average power is Irms²R for a fixed resistance.",
    "conductance (G)": "Reciprocal of resistance for an ohmic element, G = 1/R, measured in siemens.",
    "siemens (S)": "SI unit of electrical conductance, equal to one reciprocal ohm.",
    "neutral conductor": "Conductor connected to a system neutral point and intended to carry current under normal operation when required by the circuit design.",
    "line conductor": "Conductor energized relative to the circuit reference in normal operation; sometimes called a hot or phase conductor.",
    "series circuit": "Circuit arrangement in which elements share a single current path; series resistances add directly.",
    "parallel circuit": "Circuit arrangement in which branches share the same pair of nodes and hence the same voltage; branch currents add at the junction.",
    "electrical load": "Device or network that draws electrical energy from a source.",
    "circuit node": "Set of electrically connected points treated as having the same potential in a lumped circuit model.",
    "equivalent resistance": "Single resistance that reproduces the voltage-current relationship of a resistor network at its selected terminals.",
    "voltage divider": "Series impedance network producing a fraction of an input voltage at an intermediate node; loading can change the output.",
    "current divider": "Parallel impedance network in which the total current splits among branches according to their admittances.",
    "open circuit": "Interrupted or effectively infinite-impedance path through which ideal steady-state conduction current cannot flow.",
    "short circuit": "Unintended or intentional connection with very low impedance between circuit points, potentially allowing excessive current.",
    "voltmeter": "Instrument measuring potential difference across two points; an ideal voltmeter has infinite input resistance.",
    "ammeter": "Instrument measuring current in a path; an ideal series ammeter has zero internal resistance.",
    "Kirchhoff's current law (KCL)": "In a lumped circuit node, the algebraic sum of branch currents is zero when all relevant currents are accounted for; follows charge conservation.",
    "Kirchhoff's voltage law (KVL)": "In a lumped circuit model, signed voltage changes around a closed loop sum to zero when induced electromotive forces are included.",
    "circuit branch": "Path between nodes containing one or more circuit elements; its branch current is assigned a reference direction.",
    "circuit loop": "Closed path returning to its starting node, used for signed voltage balance.",
    "voltage rise": "Increase in electrical potential when traversing a circuit element in the selected reference direction.",
    "reference current direction": "Chosen arrow used to define a signed unknown current; a negative result indicates flow opposite the arrow.",
    "alternating current (AC)": "Electric current that periodically reverses direction; an alternating waveform need not be sinusoidal.",
    "direct current (DC)": "Current flowing in one direction; its magnitude may be steady or varying.",
    "waveform": "Representation of a changing electrical quantity as a function of time.",
    "sinusoidal waveform": "Periodic signal described by a sine or cosine function with amplitude, angular frequency and phase.",
    "frequency (f)": "Number of complete cycles per second, measured in hertz (Hz).",
    "period (T)": "Duration of one complete cycle of a periodic signal; T = 1/f.",
    "hertz (Hz)": "SI unit of frequency, equal to one cycle per second.",
    "angular frequency": "Rate of phase progression, ω = 2πf, expressed in radians per second.",
    "root mean square (RMS)": "Square root of the time average of a squared waveform; gives the equivalent DC heating value in a fixed resistor.",
    "peak voltage": "Maximum magnitude of a voltage waveform relative to its stated reference; a zero-offset sine has Vpeak = √2 Vrms.",
    "peak-to-peak voltage": "Difference between maximum and minimum instantaneous voltage; twice peak magnitude for a symmetric zero-offset waveform.",
    "phase angle": "Relative timing of same-frequency periodic signals expressed in degrees or radians; a full cycle corresponds to 360 degrees.",
    "zero crossing": "Instant at which a changing signal passes through zero, typically identified with its direction of transition.",
    "phase difference": "Angular displacement between two same-frequency waveforms; indicates which waveform leads or lags.",
    "capacitance (C)": "Charge stored per unit potential difference for an ideal linear capacitor, C = Q/V; measured in farads.",
    "farad (F)": "SI unit of capacitance, equal to one coulomb per volt.",
    "inductance (L)": "Property relating magnetic flux linkage to current; for a linear inductor v = L di/dt, measured in henries.",
    "henry (H)": "SI unit of inductance, equivalent to one volt-second per ampere.",
    "reactance (X)": "Imaginary part of impedance in sinusoidal steady state, measured in ohms; positive for ideal inductors and negative for ideal capacitors.",
    "inductive reactance": "Positive reactance of an ideal inductor, XL = 2πfL; increases with frequency.",
    "capacitive reactance": "Magnitude of the negative reactance of an ideal capacitor, |XC| = 1/(2πfC); decreases with frequency.",
    "impedance (Z)": "Complex ratio of voltage phasor to current phasor, Z = R + jX, measured in ohms.",
    "impedance magnitude": "Absolute value of complex impedance, |Z| = √(R² + X²); determines RMS current magnitude for a given sinusoidal RMS voltage.",
    "current lead": "Condition in which a current waveform reaches corresponding points earlier than voltage; ideal capacitive current leads voltage by 90 degrees.",
    "current lag": "Condition in which current reaches corresponding points later than voltage; ideal inductive current lags voltage by 90 degrees.",
    "electric field energy storage": "Energy stored by an ideal linear capacitor, E = CV²/2.",
    "magnetic field energy storage": "Energy stored by an ideal linear inductor, E = LI²/2.",
    "primary winding": "Transformer winding connected to the source in the stated operating arrangement.",
    "secondary winding": "Transformer winding delivering induced voltage to the load in the stated operating arrangement.",
    "magnetic core": "Magnetic path concentrating and linking flux in a transformer or inductor.",
    "magnetic flux": "Integral of magnetic flux density through a surface, measured in webers (Wb).",
    "mutual induction": "Production of electromotive force in one winding due to changing magnetic flux linked from another winding.",
    "transformer turns ratio": "Ratio of secondary to primary turns Ns/Np, equal to Vs/Vp for an ideal transformer.",
    "step-up transformer": "Transformer designed to deliver higher secondary voltage than primary voltage in the specified connection.",
    "step-down transformer": "Transformer designed to deliver lower secondary voltage than primary voltage in the specified connection.",
    "isolation transformer": "Transformer with electrically separate windings providing galvanic separation, often with a nominal 1:1 ratio.",
    "galvanic isolation": "Separation of circuits without a direct conductive path for charge flow, while signals or energy can cross through optical, magnetic or other coupling.",
    "volt-ampere (VA)": "Unit of apparent power equal to the product of RMS voltage and RMS current for a single-phase circuit.",
    "transformer current ratio": "In an ideal transformer the secondary-to-primary current ratio is Np/Ns, inverse to its voltage ratio.",
    "line-to-line voltage (VLL)": "Potential difference between two phase conductors; in a balanced wye system its RMS magnitude is √3 times line-to-neutral voltage.",
    "line-to-neutral voltage (VLN)": "Potential difference between a phase conductor and the system neutral point.",
    "wye connection (Y)": "Three-phase topology in which one end of each winding or branch connects to a common point; a neutral may be provided.",
    "delta connection (Δ)": "Three-phase topology with branches connected end to end in a closed triangle; a basic three-wire delta has no center neutral.",
    "balanced three-phase load": "Load drawing equal-magnitude phase currents with the expected 120-degree displacement in a balanced supply.",
    "unbalanced three-phase load": "Load whose phase currents differ in magnitude or phase relationship, potentially contributing to voltage imbalance and neutral loading.",
    "neutral current": "Current in a neutral conductor; ideal balanced fundamental phase currents cancel, but imbalance and certain harmonics can produce neutral current.",
    "real power (P)": "Average rate of energy transfer, measured in watts; for a balanced three-phase system P = √3 VLL IL PF.",
    "apparent power (S)": "Product of RMS voltage and current for single-phase AC; for balanced three-phase AC S = √3 VLL IL, measured in volt-amperes.",
    "power factor (PF)": "Ratio of real power to apparent power; includes phase displacement and waveform distortion where present.",
    "rotating magnetic field": "Magnetic field whose direction rotates in space, as produced by appropriately arranged balanced three-phase motor windings.",
    "fault current": "Current flowing due to an abnormal conductive path or electrical fault; magnitude depends on available sources and path impedance.",
    "available short-circuit current": "Prospective current a source and intervening network can supply into a specified short circuit at a given location.",
    "Thevenin equivalent": "Representation of a linear two-terminal network by an equivalent open-circuit voltage source in series with its equivalent impedance.",
    "bolted fault": "Fault modeled as a connection with negligible impedance at the fault point; used for short-circuit screening.",
    "three-phase fault": "Fault involving all three phase conductors; an ideal symmetrical case remains balanced.",
    "line-to-line fault": "Fault connecting two phase conductors without a ground connection.",
    "single-line-to-ground fault (SLG)": "Fault connecting one phase conductor to ground or a grounded path; depends strongly on grounding and zero-sequence impedance.",
    "double-line-to-ground fault (LLG)": "Fault involving two phase conductors and a ground path.",
    "symmetrical components": "Transformation of an unbalanced three-phase set into positive-, negative- and zero-sequence components.",
    "positive-sequence component": "Balanced three-phase component with normal phase order and equal magnitude, separated by 120 degrees.",
    "negative-sequence component": "Balanced three-phase component with reverse phase order and equal magnitude, separated by 120 degrees.",
    "zero-sequence component": "Three equal-magnitude phasors in phase with each other; current flow depends on available return paths.",
    "interrupting rating": "Specified maximum fault current a protective device can safely interrupt under its rated conditions; distinct from its normal current rating."
}
LEXICON_65_METADATA = {
    "electric charge": {
        "category": "Electrical engineering — Circuit quantities",
        "source_title": "OSEEC.002: Voltage, Current, Resistance, and Power",
        "source_url": "https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/"
    },
    "electric current": {
        "category": "Electrical engineering — Circuit quantities",
        "source_title": "OSEEC.002: Voltage, Current, Resistance, and Power",
        "source_url": "https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/"
    },
    "electrical resistance": {
        "category": "Electrical engineering — Circuit quantities",
        "source_title": "OSEEC.002: Voltage, Current, Resistance, and Power",
        "source_url": "https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/"
    },
    "coulomb (C)": {
        "category": "Electrical engineering — Circuit quantities",
        "source_title": "OSEEC.002: Voltage, Current, Resistance, and Power",
        "source_url": "https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/"
    },
    "ohm (Ω)": {
        "category": "Electrical engineering — Circuit quantities",
        "source_title": "OSEEC.002: Voltage, Current, Resistance, and Power",
        "source_url": "https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/"
    },
    "volt (V)": {
        "category": "Electrical engineering — Circuit quantities",
        "source_title": "OSEEC.002: Voltage, Current, Resistance, and Power",
        "source_url": "https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/"
    },
    "Ohm's law": {
        "category": "Electrical engineering — Circuit quantities",
        "source_title": "OSEEC.002: Voltage, Current, Resistance, and Power",
        "source_url": "https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/"
    },
    "voltage drop": {
        "category": "Electrical engineering — Circuit quantities",
        "source_title": "OSEEC.002: Voltage, Current, Resistance, and Power",
        "source_url": "https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/"
    },
    "Joule heating": {
        "category": "Electrical engineering — Circuit quantities",
        "source_title": "OSEEC.002: Voltage, Current, Resistance, and Power",
        "source_url": "https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/"
    },
    "conductance (G)": {
        "category": "Electrical engineering — Circuit quantities",
        "source_title": "OSEEC.002: Voltage, Current, Resistance, and Power",
        "source_url": "https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/"
    },
    "siemens (S)": {
        "category": "Electrical engineering — Circuit quantities",
        "source_title": "OSEEC.002: Voltage, Current, Resistance, and Power",
        "source_url": "https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/"
    },
    "neutral conductor": {
        "category": "Electrical engineering — Circuit quantities",
        "source_title": "OSEEC.002: Voltage, Current, Resistance, and Power",
        "source_url": "https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/"
    },
    "line conductor": {
        "category": "Electrical engineering — Circuit quantities",
        "source_title": "OSEEC.002: Voltage, Current, Resistance, and Power",
        "source_url": "https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/"
    },
    "series circuit": {
        "category": "Electrical engineering — Circuit topology",
        "source_title": "OSEEC.003: Series and Parallel Circuits",
        "source_url": "https://bitcoinversus.tech/2026/09/26/open-source-electrical-engineering-training-program-article-3-series-and-parallel-circuits/"
    },
    "parallel circuit": {
        "category": "Electrical engineering — Circuit topology",
        "source_title": "OSEEC.003: Series and Parallel Circuits",
        "source_url": "https://bitcoinversus.tech/2026/09/26/open-source-electrical-engineering-training-program-article-3-series-and-parallel-circuits/"
    },
    "electrical load": {
        "category": "Electrical engineering — Circuit topology",
        "source_title": "OSEEC.003: Series and Parallel Circuits",
        "source_url": "https://bitcoinversus.tech/2026/09/26/open-source-electrical-engineering-training-program-article-3-series-and-parallel-circuits/"
    },
    "circuit node": {
        "category": "Electrical engineering — Circuit topology",
        "source_title": "OSEEC.003: Series and Parallel Circuits",
        "source_url": "https://bitcoinversus.tech/2026/09/26/open-source-electrical-engineering-training-program-article-3-series-and-parallel-circuits/"
    },
    "equivalent resistance": {
        "category": "Electrical engineering — Circuit topology",
        "source_title": "OSEEC.003: Series and Parallel Circuits",
        "source_url": "https://bitcoinversus.tech/2026/09/26/open-source-electrical-engineering-training-program-article-3-series-and-parallel-circuits/"
    },
    "voltage divider": {
        "category": "Electrical engineering — Circuit topology",
        "source_title": "OSEEC.003: Series and Parallel Circuits",
        "source_url": "https://bitcoinversus.tech/2026/09/26/open-source-electrical-engineering-training-program-article-3-series-and-parallel-circuits/"
    },
    "current divider": {
        "category": "Electrical engineering — Circuit topology",
        "source_title": "OSEEC.003: Series and Parallel Circuits",
        "source_url": "https://bitcoinversus.tech/2026/09/26/open-source-electrical-engineering-training-program-article-3-series-and-parallel-circuits/"
    },
    "open circuit": {
        "category": "Electrical engineering — Circuit topology",
        "source_title": "OSEEC.003: Series and Parallel Circuits",
        "source_url": "https://bitcoinversus.tech/2026/09/26/open-source-electrical-engineering-training-program-article-3-series-and-parallel-circuits/"
    },
    "short circuit": {
        "category": "Electrical engineering — Circuit topology",
        "source_title": "OSEEC.003: Series and Parallel Circuits",
        "source_url": "https://bitcoinversus.tech/2026/09/26/open-source-electrical-engineering-training-program-article-3-series-and-parallel-circuits/"
    },
    "voltmeter": {
        "category": "Electrical engineering — Circuit topology",
        "source_title": "OSEEC.003: Series and Parallel Circuits",
        "source_url": "https://bitcoinversus.tech/2026/09/26/open-source-electrical-engineering-training-program-article-3-series-and-parallel-circuits/"
    },
    "ammeter": {
        "category": "Electrical engineering — Circuit topology",
        "source_title": "OSEEC.003: Series and Parallel Circuits",
        "source_url": "https://bitcoinversus.tech/2026/09/26/open-source-electrical-engineering-training-program-article-3-series-and-parallel-circuits/"
    },
    "Kirchhoff's current law (KCL)": {
        "category": "Electrical engineering — Circuit laws",
        "source_title": "OSEEC.004: Kirchhoff’s Laws",
        "source_url": "https://bitcoinversus.tech/2026/09/30/oseec-004-kirchhoffs-laws-kvl-kcl/"
    },
    "Kirchhoff's voltage law (KVL)": {
        "category": "Electrical engineering — Circuit laws",
        "source_title": "OSEEC.004: Kirchhoff’s Laws",
        "source_url": "https://bitcoinversus.tech/2026/09/30/oseec-004-kirchhoffs-laws-kvl-kcl/"
    },
    "circuit branch": {
        "category": "Electrical engineering — Circuit laws",
        "source_title": "OSEEC.004: Kirchhoff’s Laws",
        "source_url": "https://bitcoinversus.tech/2026/09/30/oseec-004-kirchhoffs-laws-kvl-kcl/"
    },
    "circuit loop": {
        "category": "Electrical engineering — Circuit laws",
        "source_title": "OSEEC.004: Kirchhoff’s Laws",
        "source_url": "https://bitcoinversus.tech/2026/09/30/oseec-004-kirchhoffs-laws-kvl-kcl/"
    },
    "voltage rise": {
        "category": "Electrical engineering — Circuit laws",
        "source_title": "OSEEC.004: Kirchhoff’s Laws",
        "source_url": "https://bitcoinversus.tech/2026/09/30/oseec-004-kirchhoffs-laws-kvl-kcl/"
    },
    "reference current direction": {
        "category": "Electrical engineering — Circuit laws",
        "source_title": "OSEEC.004: Kirchhoff’s Laws",
        "source_url": "https://bitcoinversus.tech/2026/09/30/oseec-004-kirchhoffs-laws-kvl-kcl/"
    },
    "alternating current (AC)": {
        "category": "Electrical engineering — AC fundamentals",
        "source_title": "OSEEC.005: AC Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/01/oseec-005-ac-fundamentals/"
    },
    "direct current (DC)": {
        "category": "Electrical engineering — AC fundamentals",
        "source_title": "OSEEC.005: AC Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/01/oseec-005-ac-fundamentals/"
    },
    "waveform": {
        "category": "Electrical engineering — AC fundamentals",
        "source_title": "OSEEC.005: AC Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/01/oseec-005-ac-fundamentals/"
    },
    "sinusoidal waveform": {
        "category": "Electrical engineering — AC fundamentals",
        "source_title": "OSEEC.005: AC Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/01/oseec-005-ac-fundamentals/"
    },
    "frequency (f)": {
        "category": "Electrical engineering — AC fundamentals",
        "source_title": "OSEEC.005: AC Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/01/oseec-005-ac-fundamentals/"
    },
    "period (T)": {
        "category": "Electrical engineering — AC fundamentals",
        "source_title": "OSEEC.005: AC Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/01/oseec-005-ac-fundamentals/"
    },
    "hertz (Hz)": {
        "category": "Electrical engineering — AC fundamentals",
        "source_title": "OSEEC.005: AC Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/01/oseec-005-ac-fundamentals/"
    },
    "angular frequency": {
        "category": "Electrical engineering — AC fundamentals",
        "source_title": "OSEEC.005: AC Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/01/oseec-005-ac-fundamentals/"
    },
    "root mean square (RMS)": {
        "category": "Electrical engineering — AC fundamentals",
        "source_title": "OSEEC.005: AC Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/01/oseec-005-ac-fundamentals/"
    },
    "peak voltage": {
        "category": "Electrical engineering — AC fundamentals",
        "source_title": "OSEEC.005: AC Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/01/oseec-005-ac-fundamentals/"
    },
    "peak-to-peak voltage": {
        "category": "Electrical engineering — AC fundamentals",
        "source_title": "OSEEC.005: AC Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/01/oseec-005-ac-fundamentals/"
    },
    "phase angle": {
        "category": "Electrical engineering — AC fundamentals",
        "source_title": "OSEEC.005: AC Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/01/oseec-005-ac-fundamentals/"
    },
    "zero crossing": {
        "category": "Electrical engineering — AC fundamentals",
        "source_title": "OSEEC.005: AC Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/01/oseec-005-ac-fundamentals/"
    },
    "phase difference": {
        "category": "Electrical engineering — AC fundamentals",
        "source_title": "OSEEC.005: AC Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/01/oseec-005-ac-fundamentals/"
    },
    "capacitance (C)": {
        "category": "Electrical engineering — Reactive components",
        "source_title": "OSEEC.006: Capacitance, Inductance, and Reactance",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-006-capacitance-inductance-reactance/"
    },
    "farad (F)": {
        "category": "Electrical engineering — Reactive components",
        "source_title": "OSEEC.006: Capacitance, Inductance, and Reactance",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-006-capacitance-inductance-reactance/"
    },
    "inductance (L)": {
        "category": "Electrical engineering — Reactive components",
        "source_title": "OSEEC.006: Capacitance, Inductance, and Reactance",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-006-capacitance-inductance-reactance/"
    },
    "henry (H)": {
        "category": "Electrical engineering — Reactive components",
        "source_title": "OSEEC.006: Capacitance, Inductance, and Reactance",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-006-capacitance-inductance-reactance/"
    },
    "reactance (X)": {
        "category": "Electrical engineering — Reactive components",
        "source_title": "OSEEC.006: Capacitance, Inductance, and Reactance",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-006-capacitance-inductance-reactance/"
    },
    "inductive reactance": {
        "category": "Electrical engineering — Reactive components",
        "source_title": "OSEEC.006: Capacitance, Inductance, and Reactance",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-006-capacitance-inductance-reactance/"
    },
    "capacitive reactance": {
        "category": "Electrical engineering — Reactive components",
        "source_title": "OSEEC.006: Capacitance, Inductance, and Reactance",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-006-capacitance-inductance-reactance/"
    },
    "impedance (Z)": {
        "category": "Electrical engineering — Reactive components",
        "source_title": "OSEEC.006: Capacitance, Inductance, and Reactance",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-006-capacitance-inductance-reactance/"
    },
    "impedance magnitude": {
        "category": "Electrical engineering — Reactive components",
        "source_title": "OSEEC.006: Capacitance, Inductance, and Reactance",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-006-capacitance-inductance-reactance/"
    },
    "current lead": {
        "category": "Electrical engineering — Reactive components",
        "source_title": "OSEEC.006: Capacitance, Inductance, and Reactance",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-006-capacitance-inductance-reactance/"
    },
    "current lag": {
        "category": "Electrical engineering — Reactive components",
        "source_title": "OSEEC.006: Capacitance, Inductance, and Reactance",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-006-capacitance-inductance-reactance/"
    },
    "electric field energy storage": {
        "category": "Electrical engineering — Reactive components",
        "source_title": "OSEEC.006: Capacitance, Inductance, and Reactance",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-006-capacitance-inductance-reactance/"
    },
    "magnetic field energy storage": {
        "category": "Electrical engineering — Reactive components",
        "source_title": "OSEEC.006: Capacitance, Inductance, and Reactance",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-006-capacitance-inductance-reactance/"
    },
    "primary winding": {
        "category": "Electrical engineering — Transformers",
        "source_title": "OSEEC.007: Transformers",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-007-transformers-turns-ratio-step-up-step-down-isolation/"
    },
    "secondary winding": {
        "category": "Electrical engineering — Transformers",
        "source_title": "OSEEC.007: Transformers",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-007-transformers-turns-ratio-step-up-step-down-isolation/"
    },
    "magnetic core": {
        "category": "Electrical engineering — Transformers",
        "source_title": "OSEEC.007: Transformers",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-007-transformers-turns-ratio-step-up-step-down-isolation/"
    },
    "magnetic flux": {
        "category": "Electrical engineering — Transformers",
        "source_title": "OSEEC.007: Transformers",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-007-transformers-turns-ratio-step-up-step-down-isolation/"
    },
    "mutual induction": {
        "category": "Electrical engineering — Transformers",
        "source_title": "OSEEC.007: Transformers",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-007-transformers-turns-ratio-step-up-step-down-isolation/"
    },
    "transformer turns ratio": {
        "category": "Electrical engineering — Transformers",
        "source_title": "OSEEC.007: Transformers",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-007-transformers-turns-ratio-step-up-step-down-isolation/"
    },
    "step-up transformer": {
        "category": "Electrical engineering — Transformers",
        "source_title": "OSEEC.007: Transformers",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-007-transformers-turns-ratio-step-up-step-down-isolation/"
    },
    "step-down transformer": {
        "category": "Electrical engineering — Transformers",
        "source_title": "OSEEC.007: Transformers",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-007-transformers-turns-ratio-step-up-step-down-isolation/"
    },
    "isolation transformer": {
        "category": "Electrical engineering — Transformers",
        "source_title": "OSEEC.007: Transformers",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-007-transformers-turns-ratio-step-up-step-down-isolation/"
    },
    "galvanic isolation": {
        "category": "Electrical engineering — Transformers",
        "source_title": "OSEEC.007: Transformers",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-007-transformers-turns-ratio-step-up-step-down-isolation/"
    },
    "volt-ampere (VA)": {
        "category": "Electrical engineering — Transformers",
        "source_title": "OSEEC.007: Transformers",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-007-transformers-turns-ratio-step-up-step-down-isolation/"
    },
    "transformer current ratio": {
        "category": "Electrical engineering — Transformers",
        "source_title": "OSEEC.007: Transformers",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-007-transformers-turns-ratio-step-up-step-down-isolation/"
    },
    "line-to-line voltage (VLL)": {
        "category": "Electrical engineering — Three-phase power",
        "source_title": "OSEEC.008: Three-Phase Power Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-008-three-phase-power-fundamentals/"
    },
    "line-to-neutral voltage (VLN)": {
        "category": "Electrical engineering — Three-phase power",
        "source_title": "OSEEC.008: Three-Phase Power Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-008-three-phase-power-fundamentals/"
    },
    "wye connection (Y)": {
        "category": "Electrical engineering — Three-phase power",
        "source_title": "OSEEC.008: Three-Phase Power Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-008-three-phase-power-fundamentals/"
    },
    "delta connection (Δ)": {
        "category": "Electrical engineering — Three-phase power",
        "source_title": "OSEEC.008: Three-Phase Power Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-008-three-phase-power-fundamentals/"
    },
    "balanced three-phase load": {
        "category": "Electrical engineering — Three-phase power",
        "source_title": "OSEEC.008: Three-Phase Power Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-008-three-phase-power-fundamentals/"
    },
    "unbalanced three-phase load": {
        "category": "Electrical engineering — Three-phase power",
        "source_title": "OSEEC.008: Three-Phase Power Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-008-three-phase-power-fundamentals/"
    },
    "neutral current": {
        "category": "Electrical engineering — Three-phase power",
        "source_title": "OSEEC.008: Three-Phase Power Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-008-three-phase-power-fundamentals/"
    },
    "real power (P)": {
        "category": "Electrical engineering — Three-phase power",
        "source_title": "OSEEC.008: Three-Phase Power Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-008-three-phase-power-fundamentals/"
    },
    "apparent power (S)": {
        "category": "Electrical engineering — Three-phase power",
        "source_title": "OSEEC.008: Three-Phase Power Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-008-three-phase-power-fundamentals/"
    },
    "power factor (PF)": {
        "category": "Electrical engineering — Three-phase power",
        "source_title": "OSEEC.008: Three-Phase Power Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-008-three-phase-power-fundamentals/"
    },
    "rotating magnetic field": {
        "category": "Electrical engineering — Three-phase power",
        "source_title": "OSEEC.008: Three-Phase Power Fundamentals",
        "source_url": "https://bitcoinversus.tech/2026/10/02/oseec-008-three-phase-power-fundamentals/"
    },
    "fault current": {
        "category": "Electrical engineering — Fault analysis",
        "source_title": "OSEEC.012: Short-Circuit and Fault Analysis",
        "source_url": "https://bitcoinversus.tech/2026/10/05/oseec-012-short-circuit-fault-analysis-thevenin-equivalents-symmetrical-components-fault-current/"
    },
    "available short-circuit current": {
        "category": "Electrical engineering — Fault analysis",
        "source_title": "OSEEC.012: Short-Circuit and Fault Analysis",
        "source_url": "https://bitcoinversus.tech/2026/10/05/oseec-012-short-circuit-fault-analysis-thevenin-equivalents-symmetrical-components-fault-current/"
    },
    "Thevenin equivalent": {
        "category": "Electrical engineering — Fault analysis",
        "source_title": "OSEEC.012: Short-Circuit and Fault Analysis",
        "source_url": "https://bitcoinversus.tech/2026/10/05/oseec-012-short-circuit-fault-analysis-thevenin-equivalents-symmetrical-components-fault-current/"
    },
    "bolted fault": {
        "category": "Electrical engineering — Fault analysis",
        "source_title": "OSEEC.012: Short-Circuit and Fault Analysis",
        "source_url": "https://bitcoinversus.tech/2026/10/05/oseec-012-short-circuit-fault-analysis-thevenin-equivalents-symmetrical-components-fault-current/"
    },
    "three-phase fault": {
        "category": "Electrical engineering — Fault analysis",
        "source_title": "OSEEC.012: Short-Circuit and Fault Analysis",
        "source_url": "https://bitcoinversus.tech/2026/10/05/oseec-012-short-circuit-fault-analysis-thevenin-equivalents-symmetrical-components-fault-current/"
    },
    "line-to-line fault": {
        "category": "Electrical engineering — Fault analysis",
        "source_title": "OSEEC.012: Short-Circuit and Fault Analysis",
        "source_url": "https://bitcoinversus.tech/2026/10/05/oseec-012-short-circuit-fault-analysis-thevenin-equivalents-symmetrical-components-fault-current/"
    },
    "single-line-to-ground fault (SLG)": {
        "category": "Electrical engineering — Fault analysis",
        "source_title": "OSEEC.012: Short-Circuit and Fault Analysis",
        "source_url": "https://bitcoinversus.tech/2026/10/05/oseec-012-short-circuit-fault-analysis-thevenin-equivalents-symmetrical-components-fault-current/"
    },
    "double-line-to-ground fault (LLG)": {
        "category": "Electrical engineering — Fault analysis",
        "source_title": "OSEEC.012: Short-Circuit and Fault Analysis",
        "source_url": "https://bitcoinversus.tech/2026/10/05/oseec-012-short-circuit-fault-analysis-thevenin-equivalents-symmetrical-components-fault-current/"
    },
    "symmetrical components": {
        "category": "Electrical engineering — Fault analysis",
        "source_title": "OSEEC.012: Short-Circuit and Fault Analysis",
        "source_url": "https://bitcoinversus.tech/2026/10/05/oseec-012-short-circuit-fault-analysis-thevenin-equivalents-symmetrical-components-fault-current/"
    },
    "positive-sequence component": {
        "category": "Electrical engineering — Fault analysis",
        "source_title": "OSEEC.012: Short-Circuit and Fault Analysis",
        "source_url": "https://bitcoinversus.tech/2026/10/05/oseec-012-short-circuit-fault-analysis-thevenin-equivalents-symmetrical-components-fault-current/"
    },
    "negative-sequence component": {
        "category": "Electrical engineering — Fault analysis",
        "source_title": "OSEEC.012: Short-Circuit and Fault Analysis",
        "source_url": "https://bitcoinversus.tech/2026/10/05/oseec-012-short-circuit-fault-analysis-thevenin-equivalents-symmetrical-components-fault-current/"
    },
    "zero-sequence component": {
        "category": "Electrical engineering — Fault analysis",
        "source_title": "OSEEC.012: Short-Circuit and Fault Analysis",
        "source_url": "https://bitcoinversus.tech/2026/10/05/oseec-012-short-circuit-fault-analysis-thevenin-equivalents-symmetrical-components-fault-current/"
    },
    "interrupting rating": {
        "category": "Electrical engineering — Fault analysis",
        "source_title": "OSEEC.012: Short-Circuit and Fault Analysis",
        "source_url": "https://bitcoinversus.tech/2026/10/05/oseec-012-short-circuit-fault-analysis-thevenin-equivalents-symmetrical-components-fault-current/"
    }
}

_seen_65 = {_term_key(term) for term in BitcoinTerminology}
LEXICON_65_SKIPPED = []
for _term, _definition in LEXICON_65_TERMS.items():
    _key = _term_key(_term)
    if not _key or _key in _seen_65:
        LEXICON_65_SKIPPED.append(_term)
        continue
    BitcoinTerminology[_term] = _definition
    _seen_65.add(_key)
LEXICON_65_ADDED = len(LEXICON_65_TERMS) - len(LEXICON_65_SKIPPED)

# Version 66: foundational physical and electrical vocabulary.
LEXICON_66_TERMS = {
    "matter (physics)": "Physical substance having mass and occupying space in ordinary macroscopic usage; atoms and their constituents form ordinary matter.",
    "atom": "Smallest unit of an element retaining its chemical identity, consisting of a nucleus and surrounding electrons.",
    "atomic nucleus": "Central region of an atom containing protons and, in most isotopes, neutrons.",
    "electron": "Elementary particle with negative electric charge; electrons are mobile charge carriers in many materials.",
    "proton": "Positively charged particle found in atomic nuclei, with charge equal in magnitude to the electron's.",
    "neutron": "Electrically neutral particle found in most atomic nuclei.",
    "elementary charge": "Magnitude of the electric charge of a proton or electron, exactly 1.602176634 × 10⁻¹⁹ C.",
    "ion": "Atom or molecule with a net electric charge because it has gained or lost electrons.",
    "positive charge": "Electric charge with the same sign as a proton's charge; like charges repel and unlike charges attract in electrostatics.",
    "negative charge": "Electric charge with the same sign as an electron's charge.",
    "electrical neutrality": "Condition in which the algebraic sum of electric charges in a body or system is zero.",
    "conservation of charge": "Principle that total net electric charge in an isolated system remains constant.",
    "static electricity": "Accumulation or redistribution of charge that produces electric fields without a sustained conduction current.",
    "electrostatic discharge (ESD)": "Rapid transfer of accumulated electric charge between bodies at different potentials.",
    "energy": "Conserved physical quantity associated with the state of a system and its interactions; can be transferred through work, heating and other processes. Its SI unit is the joule.",
    "work (physics)": "Energy transferred by a force acting through displacement: W = ∫ F·dr; for a constant force W = Fd cos θ. Measured in joules. This is distinct from economic work.",
    "power (physics)": "Rate of energy transfer or conversion, P = dE/dt; mechanical power delivered by a force is F·v. Measured in watts. Power need not involve macroscopic mechanical motion.",
    "conservation of energy": "Total energy of an isolated system remains constant; energy can change form or move between parts of a system.",
    "energy transfer": "Movement of energy across a system boundary by mechanisms such as work, heat, radiation or electrical interactions.",
    "energy conversion": "Transformation of energy from one form to another, such as electrical energy into mechanical motion or heat.",
    "work-energy theorem": "Net mechanical work on a particle equals its change in kinetic energy, Wnet = ΔK.",
    "useful energy": "Portion of transferred or converted energy that fulfills a specified intended function.",
    "energy loss": "Energy transferred into an unintended or less useful form or outside the defined system; it is not destruction of energy.",
    "energy efficiency": "Ratio of useful energy output to total energy input for a defined process, expressed as a fraction or percentage.",
    "force": "Vector interaction that changes or tends to change motion; for a constant-mass body the net force is mass times acceleration.",
    "displacement": "Vector change in position from an initial point to a final point, distinct from total path length.",
    "mechanical work": "Energy transferred by a mechanical force through displacement; zero displacement at the force application point yields zero mechanical work by that force.",
    "net work": "Algebraic sum of work performed by all forces on an object; for a particle it equals change in kinetic energy.",
    "electricity": "Set of physical phenomena associated with electric charge, its motion and electric fields. Electric current is one manifestation of electricity.",
    "circuit": "Interconnection of electrical elements forming one or more paths for charge and energy transfer; sustained conduction current requires a complete path.",
    "closed circuit": "Circuit with a complete conductive path allowing current when a suitable source drives it.",
    "electrical source": "Device or system supplying electrical energy to a circuit, such as a battery, generator or power supply.",
    "electrical component": "Individual device or element performing a function in a circuit, such as a resistor, capacitor or switch.",
    "electrical terminal": "Connection point through which an electrical component or circuit interfaces with other conductors.",
    "electrical wire": "Conductive strand or assembly used to carry current or electrical signals, often surrounded by insulation.",
    "electrical connection": "Conductive junction between circuit elements that permits current transfer, subject to its impedance.",
    "electrical switch": "Component that changes the continuity or routing of an electrical path, distinct from a network switch.",
    "battery": "Electrochemical device consisting of one or more cells that converts stored chemical energy into electrical energy during discharge.",
    "electrochemical cell": "Basic unit in which chemical reactions at electrodes exchange energy with an electrical circuit.",
    "polarity": "Designation of relative positive and negative electrical terminals or the sign of a quantity relative to a reference.",
    "electrical continuity": "Existence of a conductive path between points; a continuity indication does not establish that the path can safely carry rated current.",
    "electromotive force (EMF)": "Energy supplied per unit charge by a source, expressed in volts; despite its name it is not a mechanical force.",
    "electrical power": "Rate of electrical energy transfer at a circuit port, p = vi under a stated sign convention.",
    "conventional current": "Reference direction of electric current corresponding to net positive charge flow; electron drift in metals is generally opposite.",
    "electric field": "Vector field giving electric force per unit positive test charge, E = F/q; units N/C or V/m.",
    "electric potential": "Electric potential energy per unit charge relative to a stated reference in electrostatics; measured in volts.",
    "electric potential energy": "Energy associated with a charge's position or configuration in an electric field; for a test charge at potential V, U = qV relative to the chosen reference.",
    "electrostatic force": "Force between electric charges in a static configuration.",
    "magnetic field": "Vector field describing magnetic interactions; a moving charge experiences magnetic force q v × B.",
    "electromagnetism": "Branch of physics describing electric and magnetic fields, charges, currents and their interactions.",
    "electromagnetic induction": "Generation of electromotive force associated with changing magnetic flux through a circuit.",
    "electromagnetic radiation": "Energy propagating through electromagnetic fields, including radio waves, visible light and X-rays.",
    "photon": "Quantum of electromagnetic radiation with energy E = hf, where h is Planck's constant and f is frequency.",
    "heat": "Energy transferred between systems because of a temperature difference; heat is not a substance stored inside an object.",
    "temperature": "Thermodynamic quantity determining the direction of spontaneous heat transfer between systems in thermal contact.",
    "internal energy": "Sum of microscopic kinetic and interaction energies within a system, excluding its overall macroscopic kinetic and potential energies.",
    "thermodynamic system": "Specified quantity of matter or region selected for analysis, separated from its surroundings by a boundary.",
    "system boundary": "Real or conceptual surface separating a system from its surroundings, across which energy or matter may pass.",
    "isolated system": "System exchanging neither matter nor energy with its surroundings.",
    "first law of thermodynamics": "Energy conservation for a thermodynamic system; for a closed system with negligible macroscopic energy changes, ΔU = Q − W when W is work done by the system.",
    "kilowatt-hour (kWh)": "Energy unit equal to one kilowatt sustained for one hour, exactly 3.6 megajoules.",
    "watt-hour (Wh)": "Energy unit equal to one watt sustained for one hour, exactly 3,600 joules.",
    "megajoule (MJ)": "Energy unit equal to one million joules.",
    "energy consumption": "Quantity of energy transferred to or used by a system over a specified interval; for constant power E = Pt.",
    "power consumption": "Rate at which a device takes in energy, generally expressed in watts; distinct from accumulated energy consumption.",
    "energy intensity": "Energy input per unit of specified output, for example joules per computation or kilowatt-hours per manufactured item.",
    "average power": "Energy transferred over an interval divided by the interval duration, Pavg = ΔE/Δt.",
    "instantaneous power": "Rate of energy transfer at a particular moment; in a circuit p(t) = v(t)i(t)."
}
LEXICON_66_METADATA = {
    "matter (physics)": {
        "category": "Foundations — Matter and charge",
        "source_title": "OpenStax College Physics 2e — static electricity and charge conservation of charge",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge"
    },
    "atom": {
        "category": "Foundations — Matter and charge",
        "source_title": "OpenStax College Physics 2e — static electricity and charge conservation of charge",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge"
    },
    "atomic nucleus": {
        "category": "Foundations — Matter and charge",
        "source_title": "OpenStax College Physics 2e — static electricity and charge conservation of charge",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge"
    },
    "electron": {
        "category": "Foundations — Matter and charge",
        "source_title": "OpenStax College Physics 2e — static electricity and charge conservation of charge",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge"
    },
    "proton": {
        "category": "Foundations — Matter and charge",
        "source_title": "OpenStax College Physics 2e — static electricity and charge conservation of charge",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge"
    },
    "neutron": {
        "category": "Foundations — Matter and charge",
        "source_title": "OpenStax College Physics 2e — static electricity and charge conservation of charge",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge"
    },
    "elementary charge": {
        "category": "Foundations — Matter and charge",
        "source_title": "OpenStax College Physics 2e — static electricity and charge conservation of charge",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge"
    },
    "ion": {
        "category": "Foundations — Matter and charge",
        "source_title": "OpenStax College Physics 2e — static electricity and charge conservation of charge",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge"
    },
    "positive charge": {
        "category": "Foundations — Matter and charge",
        "source_title": "OpenStax College Physics 2e — static electricity and charge conservation of charge",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge"
    },
    "negative charge": {
        "category": "Foundations — Matter and charge",
        "source_title": "OpenStax College Physics 2e — static electricity and charge conservation of charge",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge"
    },
    "electrical neutrality": {
        "category": "Foundations — Matter and charge",
        "source_title": "OpenStax College Physics 2e — static electricity and charge conservation of charge",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge"
    },
    "conservation of charge": {
        "category": "Foundations — Matter and charge",
        "source_title": "OpenStax College Physics 2e — static electricity and charge conservation of charge",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge"
    },
    "static electricity": {
        "category": "Foundations — Matter and charge",
        "source_title": "OpenStax College Physics 2e — static electricity and charge conservation of charge",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge"
    },
    "electrostatic discharge (ESD)": {
        "category": "Foundations — Matter and charge",
        "source_title": "OpenStax College Physics 2e — static electricity and charge conservation of charge",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge"
    },
    "energy": {
        "category": "Foundations — Energy and work",
        "source_title": "OpenStax College Physics 2e — 7 section summary",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/7-section-summary"
    },
    "work (physics)": {
        "category": "Foundations — Energy and work",
        "source_title": "OpenStax College Physics 2e — 7 section summary",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/7-section-summary"
    },
    "power (physics)": {
        "category": "Foundations — Energy and work",
        "source_title": "OpenStax College Physics 2e — 7 section summary",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/7-section-summary"
    },
    "conservation of energy": {
        "category": "Foundations — Energy and work",
        "source_title": "OpenStax College Physics 2e — 7 section summary",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/7-section-summary"
    },
    "energy transfer": {
        "category": "Foundations — Energy and work",
        "source_title": "OpenStax College Physics 2e — 7 section summary",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/7-section-summary"
    },
    "energy conversion": {
        "category": "Foundations — Energy and work",
        "source_title": "OpenStax College Physics 2e — 7 section summary",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/7-section-summary"
    },
    "work-energy theorem": {
        "category": "Foundations — Energy and work",
        "source_title": "OpenStax College Physics 2e — 7 section summary",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/7-section-summary"
    },
    "useful energy": {
        "category": "Foundations — Energy and work",
        "source_title": "OpenStax College Physics 2e — 7 section summary",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/7-section-summary"
    },
    "energy loss": {
        "category": "Foundations — Energy and work",
        "source_title": "OpenStax College Physics 2e — 7 section summary",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/7-section-summary"
    },
    "energy efficiency": {
        "category": "Foundations — Energy and work",
        "source_title": "OpenStax College Physics 2e — 7 section summary",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/7-section-summary"
    },
    "force": {
        "category": "Foundations — Energy and work",
        "source_title": "OpenStax College Physics 2e — 7 section summary",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/7-section-summary"
    },
    "displacement": {
        "category": "Foundations — Energy and work",
        "source_title": "OpenStax College Physics 2e — 7 section summary",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/7-section-summary"
    },
    "mechanical work": {
        "category": "Foundations — Energy and work",
        "source_title": "OpenStax College Physics 2e — 7 section summary",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/7-section-summary"
    },
    "net work": {
        "category": "Foundations — Energy and work",
        "source_title": "OpenStax College Physics 2e — 7 section summary",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/7-section-summary"
    },
    "electricity": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "circuit": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "closed circuit": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "electrical source": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "electrical component": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "electrical terminal": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "electrical wire": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "electrical connection": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "electrical switch": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "battery": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "electrochemical cell": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "polarity": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "electrical continuity": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "electromotive force (EMF)": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "electrical power": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "conventional current": {
        "category": "Foundations — Electricity and circuits",
        "source_title": "OpenStax College Physics 2e — ohms law resistance and simple circuits",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-2-ohms-law-resistance-and-simple-circuits"
    },
    "electric field": {
        "category": "Foundations — Fields and potential",
        "source_title": "OpenStax College Physics 2e — 19 introduction to electric potential and electric energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/19-introduction-to-electric-potential-and-electric-energy"
    },
    "electric potential": {
        "category": "Foundations — Fields and potential",
        "source_title": "OpenStax College Physics 2e — 19 introduction to electric potential and electric energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/19-introduction-to-electric-potential-and-electric-energy"
    },
    "electric potential energy": {
        "category": "Foundations — Fields and potential",
        "source_title": "OpenStax College Physics 2e — 19 introduction to electric potential and electric energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/19-introduction-to-electric-potential-and-electric-energy"
    },
    "electrostatic force": {
        "category": "Foundations — Fields and potential",
        "source_title": "OpenStax College Physics 2e — 19 introduction to electric potential and electric energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/19-introduction-to-electric-potential-and-electric-energy"
    },
    "magnetic field": {
        "category": "Foundations — Fields and potential",
        "source_title": "OpenStax College Physics 2e — 19 introduction to electric potential and electric energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/19-introduction-to-electric-potential-and-electric-energy"
    },
    "electromagnetism": {
        "category": "Foundations — Fields and potential",
        "source_title": "OpenStax College Physics 2e — 19 introduction to electric potential and electric energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/19-introduction-to-electric-potential-and-electric-energy"
    },
    "electromagnetic induction": {
        "category": "Foundations — Fields and potential",
        "source_title": "OpenStax College Physics 2e — 19 introduction to electric potential and electric energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/19-introduction-to-electric-potential-and-electric-energy"
    },
    "electromagnetic radiation": {
        "category": "Foundations — Fields and potential",
        "source_title": "OpenStax College Physics 2e — 19 introduction to electric potential and electric energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/19-introduction-to-electric-potential-and-electric-energy"
    },
    "photon": {
        "category": "Foundations — Fields and potential",
        "source_title": "OpenStax College Physics 2e — 19 introduction to electric potential and electric energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/19-introduction-to-electric-potential-and-electric-energy"
    },
    "heat": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax College Physics 2e — the first law of thermodynamics",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/15-1-the-first-law-of-thermodynamics"
    },
    "temperature": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax College Physics 2e — the first law of thermodynamics",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/15-1-the-first-law-of-thermodynamics"
    },
    "internal energy": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax College Physics 2e — the first law of thermodynamics",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/15-1-the-first-law-of-thermodynamics"
    },
    "thermodynamic system": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax College Physics 2e — the first law of thermodynamics",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/15-1-the-first-law-of-thermodynamics"
    },
    "system boundary": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax College Physics 2e — the first law of thermodynamics",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/15-1-the-first-law-of-thermodynamics"
    },
    "isolated system": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax College Physics 2e — the first law of thermodynamics",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/15-1-the-first-law-of-thermodynamics"
    },
    "first law of thermodynamics": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax College Physics 2e — the first law of thermodynamics",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/15-1-the-first-law-of-thermodynamics"
    },
    "kilowatt-hour (kWh)": {
        "category": "Foundations — Measurement and energy units",
        "source_title": "OpenStax College Physics 2e — electric power and energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-4-electric-power-and-energy"
    },
    "watt-hour (Wh)": {
        "category": "Foundations — Measurement and energy units",
        "source_title": "OpenStax College Physics 2e — electric power and energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-4-electric-power-and-energy"
    },
    "megajoule (MJ)": {
        "category": "Foundations — Measurement and energy units",
        "source_title": "OpenStax College Physics 2e — electric power and energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-4-electric-power-and-energy"
    },
    "energy consumption": {
        "category": "Foundations — Measurement and energy units",
        "source_title": "OpenStax College Physics 2e — electric power and energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-4-electric-power-and-energy"
    },
    "power consumption": {
        "category": "Foundations — Measurement and energy units",
        "source_title": "OpenStax College Physics 2e — electric power and energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-4-electric-power-and-energy"
    },
    "energy intensity": {
        "category": "Foundations — Measurement and energy units",
        "source_title": "OpenStax College Physics 2e — electric power and energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-4-electric-power-and-energy"
    },
    "average power": {
        "category": "Foundations — Measurement and energy units",
        "source_title": "OpenStax College Physics 2e — electric power and energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-4-electric-power-and-energy"
    },
    "instantaneous power": {
        "category": "Foundations — Measurement and energy units",
        "source_title": "OpenStax College Physics 2e — electric power and energy",
        "source_url": "https://openstax.org/books/college-physics-2e/pages/20-4-electric-power-and-energy"
    }
}

_seen_66 = {_term_key(term) for term in BitcoinTerminology}
LEXICON_66_SKIPPED = []
for _term, _definition in LEXICON_66_TERMS.items():
    _key = _term_key(_term)
    if not _key or _key in _seen_66:
        LEXICON_66_SKIPPED.append(_term)
        continue
    BitcoinTerminology[_term] = _definition
    _seen_66.add(_key)
LEXICON_66_ADDED = len(LEXICON_66_TERMS) - len(LEXICON_66_SKIPPED)


# Headless verification avoids creating a Tkinter window.
if __name__ == "__main__" and "--check" in __import__("sys").argv:
    assert set(LEXICON_65_TERMS) == set(LEXICON_65_METADATA)
    assert not LEXICON_65_SKIPPED, LEXICON_65_SKIPPED
    assert set(LEXICON_66_TERMS) == set(LEXICON_66_METADATA)
    assert not LEXICON_66_SKIPPED, LEXICON_66_SKIPPED
    print(f"Lexicon66: {LEXICON_66_ADDED} new definitions; {len(BitcoinTerminology)} total dictionary keys")
    raise SystemExit(0)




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
root.title("The Lexicon — v66")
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
        source = LEXICON_66_METADATA.get(term) if term not in LEXICON_66_SKIPPED else None
        if source is None and term not in LEXICON_65_SKIPPED:
            source = LEXICON_65_METADATA.get(term)
        if source is None and term not in LEXICON_64_SKIPPED:
            source = LEXICON_64_METADATA.get(term)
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
