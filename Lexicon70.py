"""The Lexicon - Version 70

Version 70: the laws of thermodynamics. The terse first-law definition is
rewritten in plain language, and the zeroth, second and third laws, an
overview of all four, entropy, thermal equilibrium and absolute zero are added,
each with a source, a "why it matters" note and a picture.

Version 69 design release: a sleek two-pane interface (rounded search, two-line result
rows, reading card with category chip, source link, copy/random actions,
spotlight and recent terms). Dictionary content is identical to Lexicon68.
Also fixes the startup crash shared by v63–v68: "ideality factor" now exists
in Lexicon61, so the duplicate Lexicon63 entry is skipped instead of fatal.
Preserves versions 61–68.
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


import sys as _sys

# Data files sit next to this script, or inside the bundle when run as Lexicon.exe.
_here = Path(getattr(_sys, "_MEIPASS", Path(__file__).resolve().parent))
_missing = [name for name in (BASE_LEXICON, PREVIOUS_EXTENSION) if not (_here / name).is_file()]
if _missing:
    _message = ("The Lexicon can't find " + " and ".join(_missing) + ".\n\n"
                "Unzip the whole Lexicon folder first, keep its files together, "
                "and open Lexicon70.py from that folder. Or use Lexicon.exe, "
                "which is a single file and needs nothing else.")
    try:
        from tkinter import messagebox as _messagebox
        _alert = tk.Tk()
        _alert.withdraw()
        _messagebox.showerror("The Lexicon", _message)
        _alert.destroy()
    except tk.TclError:
        pass
    raise SystemExit(_message)
_base_terms = _literal_assignment(_here / BASE_LEXICON, "BitcoinTerminology")
_previous_terms = _literal_assignment(_here / PREVIOUS_EXTENSION, "LEXICON_62_TERMS")

_existing_terms = set(_base_terms) | set(_previous_terms)
# Terms later added to the base files are kept as-is; the Lexicon63 copy is
# skipped (v63–v68 raised here once "ideality factor" reached Lexicon61).
LEXICON_63_SKIPPED = sorted(_existing_terms.intersection(LEXICON_63_TERMS))

BitcoinTerminology = dict(_base_terms)
BitcoinTerminology.update(_previous_terms)
BitcoinTerminology.update({term: definition for term, definition in LEXICON_63_TERMS.items()
                           if term not in LEXICON_63_SKIPPED})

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

# Version 67: fiber optics courses and supplementary engineering vocabulary.
LEXICON_67_TERMS = {
    "fiber optic cable": "One or more optical fibers enclosed in protective coatings, buffers, strength members and a jacket; the cable is the assembly, not merely the glass fiber.",
    "total internal reflection": "Reflection occurring at a higher-index to lower-index boundary above the critical angle; it is a useful ray-model explanation of guidance in conventional fiber.",
    "refractive index": "Ratio of vacuum light speed to phase velocity in a material, n = c/v.",
    "critical angle": "Angle of incidence above which total internal reflection occurs for light traveling from higher to lower refractive index; sin θc = n2/n1.",
    "numerical aperture (NA)": "Measure of a fiber's acceptance cone; for an ideal step-index fiber in air NA ≈ √(ncore² − nclad²).",
    "fiber coating": "Protective polymer layer applied around glass cladding to limit surface damage and environmental stress.",
    "fiber buffer": "Protective layer or tube around coated fibers that provides mechanical protection and handling support.",
    "fiber jacket": "Outer protective cable covering chosen for installation conditions and applicable fire or environmental requirements.",
    "fiber strength member": "Reinforcing material such as aramid yarn or fiberglass that carries specified mechanical loads rather than transferring them to the glass.",
    "invisible laser radiation": "Optical radiation outside visible wavelengths that may injure eyes without a visible warning; never inspect a potentially live fiber directly.",
    "fiber shard": "Small glass fragment created during cutting or cleaving; requires approved collection and disposal to avoid puncture injuries.",
    "inspect-clean-inspect": "Connector maintenance workflow: inspect using approved safe equipment, clean if necessary, then reinspect before mating.",
    "fiber inspection probe": "Instrument with an appropriate adapter and indirect imaging for assessing connector end-face condition; use only within its safety rating.",
    "optical power meter (OPM)": "Calibrated instrument measuring optical power at a selected wavelength; may display watts, dBm or relative dB.",
    "optical light source (OLS)": "Test instrument emitting specified optical wavelengths and power for attenuation measurement with a compatible meter.",
    "decibel (dB)": "Logarithmic ratio; for power, 10 log10(P2/P1). It is not an absolute unit of optical power.",
    "optical wavelength": "Spatial period of an optical wave; telecom wavelengths usually refer to vacuum wavelength, expressed in nanometers.",
    "nanometer (nm)": "One billionth of a meter, commonly used to specify optical wavelengths.",
    "receive optical power (Rx power)": "Optical power reaching a receiver's input, normally specified in dBm or milliwatts.",
    "transmit optical power (Tx power)": "Optical power launched by a transmitter into a specified reference plane or link.",
    "optical reference level": "Baseline power reading established with an approved reference configuration against which relative loss is calculated.",
    "wavelength calibration": "Matching the meter's calibration setting to the test wavelength so detector responsivity is interpreted correctly.",
    "Fresnel reflection": "Reflection at a refractive-index discontinuity, such as a glass-air interface.",
    "receive fiber": "Known fiber length connected beyond the far-end connector so an OTDR can characterize that connector.",
    "OTDR pulse width": "Duration of each launched test pulse; longer pulses typically improve range at the expense of event separation.",
    "OTDR range": "Configured measurement distance window, selected to encompass the link and test cords.",
    "OTDR event": "Localized change in backscatter or reflected power associated with a connector, splice, bend, break or other feature.",
    "event dead zone": "Minimum separation after a reflective event at which another reflective event can be detected; distinct from attenuation dead zone.",
    "attenuation dead zone": "Distance after a reflective event required for the trace to recover sufficiently to measure subsequent loss accurately.",
    "OTDR dynamic range": "Instrument's usable measurement span between its reference backscatter level and specified noise floor, under stated settings.",
    "fiber group index": "Index relating vacuum light speed to group velocity; used to convert optical pulse round-trip time into distance.",
    "OTDR trace": "Graph of returned optical signal versus inferred distance; slope and events help characterize a fiber.",
    "OTDR event table": "Instrument-generated list of detected events, estimated distances, losses and reflectances; requires trace review.",
    "reflective event": "OTDR feature producing a localized reflection, often at an interface or discontinuity.",
    "nonreflective event": "OTDR feature with a loss step but no prominent reflection, commonly associated with a fusion splice or bend.",
    "fiber connector ferrule": "Precision structure holding and aligning one or more fiber end faces at a mating interface.",
    "fiber adapter": "Alignment component coupling two compatible fiber connectors, often using a sleeve or array alignment mechanism.",
    "physical contact (PC) polish": "Rounded fiber end-face geometry intended to bring mating fiber cores into physical contact and reduce reflection.",
    "ultra physical contact (UPC)": "Refined physical-contact end-face polish designed for low reflectance; not compatible for direct mating with APC.",
    "angled physical contact (APC)": "Angled end-face geometry, commonly 8 degrees, that directs reflected light away from the guided core mode.",
    "MTP connector": "Trademarked MPO-family multifiber connector design; not a separate universal polarity standard.",
    "MPO guide pins": "Alignment pins used to position mating multifiber ferrules accurately; pin configuration must match the intended connection.",
    "connector key orientation": "Orientation of the connector's mechanical key relative to its mating interface; does not by itself establish end-to-end fiber polarity.",
    "fiber polarity": "Mapping of individual fiber paths between endpoints so each intended transmitter reaches its intended receiver.",
    "fiber duplex pair": "Two optical fibers arranged for transmit and receive paths in a typical bidirectional duplex connection.",
    "optical loss test set (OLTS)": "Calibrated light-source and power-meter system measuring end-to-end optical insertion loss.",
    "test reference cord (TRC)": "Qualified reference-grade fiber test cord used to establish and maintain a repeatable loss measurement reference.",
    "one-cord reference method": "Loss-test referencing configuration using one test reference cord; the subsequently measured link includes its two end connections when configured according to the applicable method.",
    "two-cord reference method": "Loss-test referencing configuration using two cords; reference connection effects differ from a one-cord reference.",
    "three-cord reference method": "Loss-test referencing configuration using three cords; measured boundaries depend on the prescribed method.",
    "reference verification": "Checking reference-cord condition and reference stability against the applicable test requirements before accepting measurements.",
    "fiber link acceptance limit": "Maximum allowable measured loss or other specified acceptance criterion for a defined cabling link.",
    "fiber test uncertainty": "Combined uncertainty from instrument accuracy, reference quality, launch conditions, connections and repeatability.",
    "fusion splice": "Permanent fiber joint created by aligning prepared glass ends and fusing them, typically with an electric arc.",
    "mechanical splice": "Fiber joint using mechanical alignment and often index-matching material rather than melting the glass.",
    "fusion splicer": "Instrument aligning prepared fibers and creating a fusion joint using controlled heating.",
    "fiber cleaver": "Precision tool producing a controlled glass end face for splicing or connector preparation.",
    "cleave angle": "Angular deviation of a cleaved fiber face from the intended perpendicular plane; excessive deviation can impair splicing.",
    "core alignment splicer": "Fusion splicer using optical imaging or other measurements to align fiber cores before joining.",
    "cladding alignment splicer": "Fusion splicer aligning the outer glass cladding geometry rather than directly imaging the core.",
    "splice protection sleeve": "Heat-shrink or other protective assembly reinforcing a completed fusion splice.",
    "splice loss estimate": "Splicer's calculated prediction of splice attenuation; not a substitute for the specified optical acceptance measurement.",
    "minimum bend radius": "Smallest permitted cable or fiber curvature radius under specified installation or operating conditions; consult the cable specification.",
    "pulling tension": "Tensile force applied during cable placement; must remain within the cable's installation rating.",
    "crush resistance": "Specified ability of a cable to tolerate lateral compressive loading without unacceptable damage or performance change.",
    "fiber slack loop": "Stored excess cable length routed within allowable bend radius for service or future restoration.",
    "fiber cable tray": "Support pathway carrying fiber cables while maintaining mechanical protection, separation and bend constraints.",
    "innerduct": "Subduct placed within a conduit to provide separate protected paths for cables.",
    "pulling grip": "Approved attachment that transfers installation pulling force to the cable's designated load-bearing structure.",
    "fiber continuity test": "Verification that an optical path exists between identified endpoints; does not prove acceptable attenuation or correct service mapping.",
    "fiber fault isolation": "Systematic narrowing of a link failure to a defined segment, connection, device or condition using records and appropriate test results.",
    "fiber restoration": "Controlled recovery of an interrupted optical service, including repair, verification and documentation.",
    "baseline OTDR trace": "Reference trace recorded under known conditions for comparison with later measurements of the same fiber.",
    "fiber link loss change": "Difference between comparable optical loss measurements over time; requires consistent wavelength, reference and test boundaries.",
    "fiber optic link certification": "Documented assessment of installed optical cabling against specified test methods and acceptance limits.",
    "Tier 1 fiber testing": "Common cabling-test designation for basic length, polarity and insertion-loss testing using an appropriate loss test set.",
    "Tier 2 fiber testing": "Common designation for extended characterization using OTDR in addition to basic required link tests.",
    "fiber test report": "Documented results identifying endpoints, fiber type, wavelengths, reference method, measured loss, limits and instrument details.",
    "optical transceiver": "Module or assembly combining optical transmission and reception with electrical host interfaces.",
    "transceiver hot plugging": "Insertion or removal of a module while equipment is powered, only when the host and approved operating procedure support it.",
    "transceiver seating": "Correct mechanical engagement and electrical connection of an optical module in its compatible host cage.",
    "optical module compatibility": "Agreement between host and module requirements including form factor, electrical interface, power, thermal limits, management and optical specification.",
    "loss of signal (LOS)": "Receiver indication that incoming optical signal is absent or below its specified detection condition.",
    "digital diagnostic monitoring (DDM)": "Module telemetry for supported parameters such as optical power, temperature, supply voltage and laser bias; often called DOM.",
    "optical distribution frame (ODF)": "Structured fiber termination, interconnection and cable-management assembly.",
    "fiber patch panel": "Panel providing accessible optical terminations and managed cross-connections.",
    "fiber cassette": "Modular enclosure organizing fiber terminations or transitions, often between array and duplex connectors.",
    "fiber pigtail": "Short fiber with a factory-installed connector at one end and a bare or prepared end for joining.",
    "fiber trunk cable": "Multi-fiber backbone assembly connecting distribution points or equipment groups.",
    "fiber cross-connect": "Managed interconnection between terminated fiber paths using patch cords or jumpers.",
    "fiber port labeling": "Consistent identification of panels, ports, fiber positions and endpoints for installation and troubleshooting.",
    "fiber end face": "Polished terminal surface of a fiber connector through which optical energy couples to the mating fiber.",
    "connector contamination": "Dust, oil or other foreign material on a connector interface that can increase loss, reflection or physical damage.",
    "end-face scratch": "Linear surface defect evaluated according to its location and applicable inspection criteria.",
    "IEC 61300-3-35": "International standard for visual inspection of fiber-optic connectors and fiber-stub transceivers, with criteria dependent on connector type and zones.",
    "fiber inspection zone": "Defined region of a connector end face used to classify defects and contamination for the applicable acceptance criteria.",
    "connector pass/fail grading": "Comparison of end-face inspection results with an applicable criteria set; a visual pass does not replace optical testing.",
    "splice tray": "Protective organizer holding fiber splices and routed slack within specified bend constraints.",
    "fiber splice closure": "Enclosure protecting spliced fibers from environmental and mechanical exposure.",
    "cable entry seal": "Closure or enclosure component sealing a cable entry against specified environmental ingress.",
    "fiber routing channel": "Managed pathway inside a tray or enclosure that guides fibers without pinching or excessive bending.",
    "splice closure acceptance": "Inspection and documentation of routing, splice protection, sealing, identification and specified optical results before handoff.",
    "live fiber identifier (LFI)": "Approved instrument detecting optical activity or modulated test tones in a fiber, often using controlled bend coupling.",
    "optical identification tone": "Modulated optical signal at a specified identification frequency used to distinguish a fiber path with compatible test equipment.",
    "live-fiber detection": "Determining whether optical activity is present without treating a negative instrument reading as proof of eye safety.",
    "non-disruptive fiber tracing": "Approved tracing approach intended to avoid interrupting service; actual disturbance risk depends on equipment, fiber and procedure.",
    "passive optical network (PON)": "Point-to-multipoint optical access network using passive distribution components between central and subscriber equipment.",
    "optical line terminal (OLT)": "Central-office or headend equipment controlling and terminating a PON.",
    "optical network unit (ONU)": "Device terminating a subscriber-side or remote PON connection; an ONT is a customer-terminal form.",
    "passive optical splitter": "Passive component distributing input optical power among multiple output paths, or combining light in reverse.",
    "split ratio": "Number of output branches relative to input paths, such as 1:32; ideal equal split loss is 10 log10(N) dB.",
    "splitter excess loss": "Additional attenuation beyond ideal power division, arising from component imperfections.",
    "PON optical distribution network (ODN)": "Passive fiber, connector, splice and splitter infrastructure between OLT and ONUs.",
    "PON downstream": "Transmission from OLT toward ONU/ONT; wavelength and access method depend on the PON standard.",
    "PON upstream": "Transmission from ONU/ONT toward OLT; shared upstream access is coordinated by the relevant protocol.",
    "macrobending": "Curvature of fiber on a relatively large scale that can cause guided optical power to radiate out of the core.",
    "microbending": "Small-scale local fiber deformation that couples optical modes and may increase attenuation.",
    "bend-induced loss": "Incremental optical attenuation attributable to fiber deformation or curvature.",
    "dual-wavelength OTDR": "OTDR testing at two wavelengths to compare event behavior; differing losses can indicate bends but are not conclusive alone.",
    "differential event loss": "Difference in measured loss for the same event at two wavelengths, for example L1550 − L1310.",
    "MPO Type A polarity": "Straight-through array cable mapping in which fiber position i corresponds to position i at the opposite end.",
    "MPO Type B polarity": "Reversed array cable mapping in which position i corresponds to N+1−i for an N-fiber array.",
    "MPO Type C polarity": "Array cable mapping that swaps adjacent fiber pairs, such as positions 1 and 2.",
    "MPO polarity test": "Verification of each array position's end-to-end destination, independent of optical insertion-loss acceptance.",
    "MPO fanout": "Assembly transitioning one multifiber connector into multiple separate connectors or fiber pairs.",
    "fiber color code": "Ordered color scheme identifying fibers or buffer tubes within a cable; confirm the actual manufacturer and applicable standard.",
    "buffer tube": "Protective tube containing one or more fibers, frequently used in loose-tube cables.",
    "fiber strand number": "Documented numerical identity of an individual fiber within its cable or subunit.",
    "high-count fiber cable": "Cable containing a large number of individual optical fibers, often organized in tubes, ribbons or subunits.",
    "fiber ribbon": "Group of fibers arranged in a flat or flexible bonded array for handling and mass splicing.",
    "TIA-598 fiber color coding": "Telecommunications cabling color identification convention; actual cable markings and project documentation must be confirmed.",
    "encircled flux (EF)": "Fraction of total optical power contained within a specified radial distance from a multimode fiber core center; used to define controlled launch conditions.",
    "multimode launch condition": "Spatial distribution of light injected into supported fiber modes, influencing measured loss.",
    "mode-selective loss": "Attenuation that differs among guided modes, making measured multimode loss sensitive to launch distribution.",
    "launch conditioning": "Control of the optical mode distribution entering the fiber to achieve a specified test launch.",
    "overfilled launch": "Launch exciting a broad distribution of modes, potentially including higher-order modes.",
    "restricted launch": "Launch exciting a narrower subset of guided modes; not automatically equivalent to a standards-compliant encircled-flux condition.",
    "optical link budget": "Accounting of transmitter output, receiver sensitivity, path losses, penalties and design margin for a specified optical link.",
    "optical power budget": "Difference between specified transmitter power and receiver sensitivity in dB, under matched operating conditions.",
    "optical loss budget": "Maximum permitted or predicted accumulated attenuation of a fiber path and its connections.",
    "optical design margin": "Allowance reserved for uncertainty, aging, environmental effects or future changes beyond modeled losses.",
    "receiver sensitivity": "Minimum optical input power needed to meet a specified error-performance criterion under defined conditions.",
    "receiver overload": "Maximum specified receiver input power beyond which performance or operation may be impaired.",
    "optical attenuator": "Passive component introducing controlled optical loss, for example to keep receive power within its specified range.",
    "guided optical mode": "Allowed electromagnetic field distribution propagating in a waveguide with its characteristic propagation constant.",
    "mode field diameter (MFD)": "Measure of the effective transverse size of the fundamental optical mode, not necessarily equal to physical core diameter.",
    "modal dispersion": "Pulse broadening caused by different propagation delays of modes in multimode fiber.",
    "polarization mode dispersion (PMD)": "Differential group delay between principal polarization states in fiber, usually varying with wavelength and environment.",
    "pulse broadening": "Increase in optical pulse duration caused by dispersion or other system effects, potentially causing intersymbol interference.",
    "dispersion coefficient": "Chromatic group-delay variation per wavelength interval and fiber length, commonly in ps/(nm·km).",
    "differential group delay (DGD)": "Difference in arrival time between two propagation modes or principal polarization states.",
    "step-index fiber": "Fiber with approximately uniform core index and an abrupt index transition at the cladding.",
    "graded-index fiber": "Fiber with a radially varying core refractive index designed to reduce modal delay differences.",
    "SFP (small form-factor pluggable)": "Compact pluggable module form-factor family; supported rates and protocols depend on the variant and host.",
    "SFP28": "SFP-family form factor commonly associated with a single nominal 25 Gb/s electrical lane.",
    "QSFP (quad small form-factor pluggable)": "Pluggable module family based on four electrical lanes; actual module speed and optics depend on variant.",
    "QSFP28": "QSFP-family module format commonly associated with four nominal 25 Gb/s electrical lanes and 100 Gb/s Ethernet.",
    "QSFP56": "QSFP-family format commonly associated with four nominal 50 Gb/s electrical lanes and 200 Gb/s Ethernet.",
    "QSFP-DD": "Double-density QSFP form factor using eight host electrical lanes; supported aggregate rate depends on lane generation.",
    "OSFP": "Octal small form factor pluggable module format using eight host electrical lanes and a distinct mechanical and thermal design.",
    "optical reach": "Specified supported link length under the relevant optical, fiber, loss, dispersion and error-performance requirements.",
    "optical interoperability": "Ability of two optical endpoints to communicate when their signaling, lane mapping, wavelengths and optical specifications are compatible.",
    "parallel optics": "Optical transmission using several physical fiber lanes simultaneously.",
    "wavelength-multiplexed optics": "Optical transmission carrying multiple wavelength channels on a shared fiber path.",
    "bidirectional optic (BiDi)": "Optic using distinct directions or wavelengths to transmit and receive over a shared fiber, requiring compatible peers.",
    "non-return-to-zero (NRZ)": "Binary line signaling using two levels with no mandatory return to a baseline within each symbol.",
    "four-level pulse amplitude modulation (PAM4)": "Signaling using four amplitude levels to encode two bits per symbol before overhead.",
    "baud": "Unit of symbol rate, equal to one symbol per second; not necessarily one bit per second.",
    "symbol rate": "Number of transmitted symbols per second; gross bit rate depends on bits per symbol and coding.",
    "eye diagram": "Superposition of many symbol intervals used to visualize timing and amplitude margins, noise and distortion.",
    "bit error rate (BER)": "Ratio of erroneous bits to examined bits over a defined measurement interval.",
    "pre-FEC BER": "Estimated or measured bit error ratio before forward error correction.",
    "post-FEC BER": "Bit error ratio after forward error correction, subject to measurement duration and method.",
    "forward error correction (FEC)": "Coding that adds redundant information so a receiver can correct supported error patterns without retransmission.",
    "intersymbol interference (ISI)": "Distortion in which one transmitted symbol affects neighboring symbol decisions.",
    "coarse wavelength division multiplexing (CWDM)": "WDM using relatively widely spaced optical channels; applicable grid is defined by ITU-T G.694.2.",
    "dense wavelength division multiplexing (DWDM)": "WDM using closely spaced optical frequency channels, commonly within telecom amplifier bands.",
    "optical multiplexer (mux)": "Component combining distinct wavelength channels into a shared optical path.",
    "optical demultiplexer (demux)": "Component separating a multiplexed optical signal into constituent wavelength channels.",
    "optical channel spacing": "Difference in center frequencies or wavelengths of adjacent optical channels.",
    "ITU-T DWDM frequency grid": "Standardized optical frequency allocations for DWDM systems, including fixed and flexible grid arrangements.",
    "flex-grid optical slot": "Optical spectrum allocation identified by center frequency and slot width under a flexible grid.",
    "optical guard band": "Reserved spectral separation reducing overlap or interference between allocated channels.",
    "erbium-doped fiber amplifier (EDFA)": "Optical amplifier using pumped erbium ions in fiber to amplify light in supported wavelength bands.",
    "Raman amplifier": "Amplifier using stimulated Raman scattering to transfer optical pump energy into signal wavelengths.",
    "optical gain": "Ratio of output signal power to input signal power, normally expressed in dB.",
    "optical noise figure": "Degradation of signal-to-noise ratio caused by an optical amplifier under specified measurement conditions.",
    "amplified spontaneous emission (ASE)": "Broadband optical noise generated when spontaneous emission is amplified in an optical amplifier.",
    "optical signal-to-noise ratio (OSNR)": "Ratio of optical signal power to noise power within a specified reference bandwidth.",
    "optical span": "Fiber transmission segment between defined network elements, often between amplifiers or terminals.",
    "optical amplifier saturation": "Operating condition in which increasing input power reduces available gain due to finite amplifier resources.",
    "coherent optical transmission": "Optical communication using amplitude and phase information, typically with polarization multiplexing and a coherent receiver.",
    "in-phase and quadrature modulation (I/Q)": "Representation of a modulated carrier using two orthogonal components, enabling amplitude and phase encoding.",
    "quadrature phase shift keying (QPSK)": "Modulation using four phase states to encode two bits per symbol before coding.",
    "quadrature amplitude modulation (QAM)": "Modulation using a constellation of amplitude and phase states; bits per symbol depend on constellation size.",
    "coherent receiver": "Receiver mixing incoming light with a local optical oscillator to recover field information.",
    "local oscillator laser": "Reference laser used in coherent optical detection to convert received field information into electrical signals.",
    "optical digital signal processing (DSP)": "Digital processing used to recover optical data and compensate supported impairments such as dispersion or polarization mixing.",
    "dual-polarization modulation": "Sending independent information on two orthogonal optical polarization states.",
    "optical constellation diagram": "Plot of received I/Q symbol estimates showing modulation states and impairments.",
    "optical Kerr effect": "Intensity-dependent refractive index change in a material, underlying several fiber nonlinearities.",
    "self-phase modulation (SPM)": "Optical phase change caused by a signal's own intensity-dependent refractive index.",
    "cross-phase modulation (XPM)": "Phase change of one optical channel caused by intensity variations in other channels.",
    "four-wave mixing (FWM)": "Nonlinear interaction generating new optical frequency components from interacting waves.",
    "stimulated Brillouin scattering (SBS)": "Nonlinear optical interaction with acoustic waves that can transfer signal power into frequency-shifted scattered light.",
    "stimulated Raman scattering (SRS)": "Nonlinear optical interaction transferring energy from higher-frequency light to lower-frequency light through material vibrations.",
    "optical launch-power optimization": "Selection of launch power balancing noise, receiver requirements and nonlinear impairments.",
    "reconfigurable optical add-drop multiplexer (ROADM)": "Optical network element remotely selecting wavelength channels to add, drop or pass through.",
    "wavelength selective switch (WSS)": "Optical switching component directing individual spectral channels or slots to selected output ports.",
    "optical add-drop multiplexer (OADM)": "Device adding or removing selected wavelength channels while passing others through.",
    "colorless ROADM": "ROADM architecture allowing an add/drop port to support selectable wavelengths rather than a fixed assigned color.",
    "directionless ROADM": "ROADM architecture allowing an add/drop channel to connect to multiple network directions through reconfiguration.",
    "contentionless ROADM": "ROADM architecture designed to avoid specified wavelength-contention constraints at add/drop resources.",
    "optical line system": "Collection of optical transport equipment managing wavelength channels, amplification, switching and fiber spans.",
    "optical network protection": "Preplanned alternate optical or service path used to recover from specified failures.",
    "optical network restoration": "Recovery using network reconfiguration or alternate paths following a failure, potentially without a preallocated dedicated path.",
    "1+1 optical protection": "Protection architecture transmitting traffic over working and protection paths simultaneously, with receiving-side selection.",
    "shared-risk link group (SRLG)": "Set of links exposed to a common failure risk such as a shared conduit or bridge.",
    "fiber route diversity": "Use of physically separate routes to reduce common-cause outages.",
    "optical performance monitoring (OPM)": "Monitoring optical channel quality and operating parameters such as power, OSNR or error indicators.",
    "optical telemetry": "Remotely collected optical-system measurements and status information over time.",
    "laser bias current": "Electrical current driving a laser diode's operating point, commonly exposed by module diagnostics.",
    "optical power alarm": "Module or system indication that measured optical power has crossed a defined alarm threshold.",
    "optical performance baseline": "Recorded normal operating measurements used to recognize deviations under comparable conditions.",
    "optical transport network (OTN)": "ITU-T digital transport architecture for mapping, multiplexing, monitoring and protecting client signals over optical networks.",
    "optical channel data unit (ODU)": "OTN digital container carrying client payload and associated path-monitoring overhead.",
    "optical channel transport unit (OTU)": "OTN transport signal including an ODU and transport overhead, with applicable FEC.",
    "OTN client mapping": "Adaptation of a client signal into an OTN payload container according to the applicable mapping procedure.",
    "optical channel (OCh)": "Wavelength-level optical transport entity carrying an optical signal across the network.",
    "optical reflectance": "Ratio of reflected optical power to incident power at an event; expressed as 10 log10(Pr/Pi), usually negative in dB.",
    "discrete-event reflectance": "Reflection attributed to one localized optical discontinuity rather than the aggregate link return.",
    "aggregate optical return loss": "Total returned optical power from reflections and backscatter across a defined link, expressed as positive return loss.",
    "index-matching material": "Material selected to reduce refractive-index mismatch at an optical interface and thereby reduce reflection.",
    "OTDR gainer": "Apparent negative event loss caused by differing backscatter characteristics across an interface; not actual optical gain.",
    "bidirectional OTDR averaging": "Averaging corresponding event-loss estimates from both fiber directions to reduce backscatter mismatch bias.",
    "backscatter coefficient mismatch": "Difference in backscatter properties between joined fibers that can bias a single-direction OTDR event-loss estimate.",
    "OTDR trace alignment": "Matching physical event locations between directionally reversed traces using documented lengths and reference points.",
    "distributed temperature sensing (DTS)": "Fiber-optic method estimating temperature along a fiber from temperature-dependent optical scattering or other effects.",
    "Raman backscatter": "Inelastically scattered light returned from fiber, with frequency shifts related to molecular vibrations.",
    "Stokes scattering": "Inelastic scattering in which scattered photons have lower energy than incident photons.",
    "anti-Stokes scattering": "Inelastic scattering in which scattered photons gain energy from material excitations; intensity is temperature dependent.",
    "DTS calibration": "Establishing instrument and fiber response against known temperatures and correcting relevant attenuation effects.",
    "hotspot localization": "Determining the position of elevated temperature along a distributed sensing fiber.",
    "Brillouin distributed sensing": "Estimating strain and/or temperature along fiber from changes in Brillouin scattering frequency or related observables.",
    "Brillouin frequency shift": "Frequency difference between incident light and Brillouin-scattered light, sensitive to material strain and temperature.",
    "Brillouin optical time-domain analysis (BOTDA)": "Distributed sensing technique commonly using counterpropagating pump and probe signals to measure stimulated Brillouin response.",
    "Brillouin optical time-domain reflectometry (BOTDR)": "Distributed sensing technique measuring spontaneous Brillouin backscatter, commonly from one accessible fiber end.",
    "strain-temperature cross-sensitivity": "Condition in which a sensing observable responds to both strain and temperature, requiring independent information or compensation.",
    "fiber Bragg grating (FBG)": "Periodic refractive-index modulation in a fiber core reflecting a selected wavelength band.",
    "Bragg wavelength": "Peak reflected wavelength of an ideal fiber Bragg grating, λB = 2neffΛ.",
    "grating period": "Spatial spacing between repeating refractive-index features in a grating.",
    "fiber strain sensor": "Optical sensing element or distributed fiber system whose measured response changes with mechanical strain.",
    "optical interrogator": "Instrument launching light into a sensor and measuring returned or transmitted optical information to infer the measurand.",
    "distributed acoustic sensing (DAS)": "Fiber-optic sensing using coherent returned light to measure dynamic deformation along a fiber; not equivalent to conventional microphone recording.",
    "sensing gauge length": "Fiber interval over which a distributed sensing system estimates strain or another measurand.",
    "strain rate": "Time rate of change of strain; distinct from strain magnitude.",
    "phase-sensitive OTDR": "Reflectometry method analyzing phase-sensitive changes in coherent backscatter to detect disturbances along fiber.",
    "optical frequency-domain reflectometry (OFDR)": "Technique sweeping optical frequency and analyzing interference to infer reflection or scattering versus distance.",
    "swept laser": "Laser whose optical frequency is varied over a controlled interval during measurement.",
    "optical interferometer": "Instrument combining optical fields so their relative phase or delay produces measurable interference.",
    "OFDR spatial resolution": "Smallest nominal separable distance scale; ideal estimate Δz ≈ c/(2ngB) for sweep bandwidth B and group index ng.",
    "optical sampling interval": "Spacing between recorded or reconstructed measurement points, distinct from physical spatial resolution.",
    "polarization-maintaining fiber (PM fiber)": "Fiber deliberately introducing birefringence to help preserve polarization launched along a principal axis.",
    "birefringence": "Difference in refractive indices or propagation constants for orthogonal polarization modes.",
    "principal polarization axes": "Orthogonal eigenaxes along which polarization modes propagate with characteristic phase indices.",
    "polarization beat length": "Distance over which two polarization modes accumulate 2π relative phase; Lb = λ/|Δn|.",
    "polarization extinction ratio (PER)": "Ratio of power in desired polarization to orthogonal unwanted polarization, usually expressed in dB.",
    "polarization-dependent loss (PDL)": "Variation in optical attenuation with input polarization state.",
    "PANDA fiber": "Polarization-maintaining fiber design using two stress-applying rods near the core.",
    "fast axis": "Principal polarization axis with lower effective phase index and higher phase velocity.",
    "slow axis": "Principal polarization axis with higher effective phase index and lower phase velocity.",
    "bend-insensitive single-mode fiber": "Single-mode fiber engineered to reduce macrobending loss under specified conditions; minimum bend limits still apply.",
    "ITU-T G.657": "Family of recommendations for bending-loss-insensitive single-mode optical fiber and cable.",
    "ITU-T G.652": "Recommendation defining characteristics of conventional single-mode optical fiber and cable.",
    "trench-assisted fiber": "Fiber design using a depressed-index region around the core to improve mode confinement and reduce bend loss.",
    "digital optical monitoring (DOM)": "Module telemetry reporting supported optical power, temperature, supply voltage, laser bias and alarm information.",
    "optical lane": "Individual optical signaling path, associated with a fiber, wavelength or other distinct optical channel.",
    "host electrical lane": "Individual high-speed electrical signaling path between a host ASIC and pluggable optical module.",
    "optical lane alarm": "Warning or alarm associated with an individual optical channel; interpretation depends on the module and host.",
    "module temperature telemetry": "Transceiver-reported temperature measurement used with specified warning and alarm limits.",
    "800G breakout": "Configuration dividing a supported 800 Gb/s parent interface into separately managed lower-rate interfaces, subject to module and host lane mapping.",
    "optical lane mapping": "Association of logical data lanes, host electrical lanes and optical channels across a module or link.",
    "port channelization": "Partitioning physical port resources into multiple logical interfaces according to supported hardware and software configurations.",
    "optical transceiver cage": "Host mechanical and electrical receptacle designed for a specific pluggable module form factor.",
    "common management interface specification (CMIS)": "Management specification used by supported pluggable modules to expose capabilities, state, configuration and telemetry.",
    "module power class": "Specified module power-consumption category used to assess host power delivery and thermal compatibility.",
    "optical waveguide": "Structure confining electromagnetic light propagation in one or more supported modes.",
    "core diameter": "Physical diameter of the central guiding region of an optical fiber.",
    "cladding diameter": "Outside diameter of the glass cladding, commonly 125 µm for standard telecom fibers.",
    "fiber optic patch cord": "Connectorized fiber cable used to interconnect equipment or panels.",
    "tight-buffered fiber": "Fiber with protective buffer material applied closely around its coated glass.",
    "loose-tube fiber": "Cable construction allowing fibers to move within protective tubes to reduce mechanical stress.",
    "armored fiber cable": "Cable with protective armor for specified mechanical and environmental conditions.",
    "OS1 fiber": "Single-mode cabling category historically associated with specified indoor cable attenuation limits; verify the applicable standard.",
    "OS2 fiber": "Single-mode cabling category with specified low attenuation characteristics; verify the applicable cable standard.",
    "OM1 fiber": "Legacy multimode cabling category typically using 62.5/125 µm fiber.",
    "OM2 fiber": "Multimode cabling category typically using 50/125 µm fiber.",
    "OM3 fiber": "Laser-optimized 50/125 µm multimode fiber category.",
    "OM4 fiber": "Laser-optimized 50/125 µm multimode fiber category with greater specified modal bandwidth than OM3.",
    "OM5 fiber": "Wideband multimode fiber category specified for use over multiple short wavelengths.",
    "effective modal bandwidth (EMB)": "Multimode bandwidth measure accounting for mode delays under specified laser-launch assumptions.",
    "vertical-cavity surface-emitting laser (VCSEL)": "Semiconductor laser emitting perpendicular to its wafer surface, commonly used in short-reach multimode optics.",
    "distributed feedback laser (DFB laser)": "Semiconductor laser using a distributed grating to select a narrow optical emission spectrum.",
    "electro-absorption modulated laser (EML)": "Optical source combining a laser and electro-absorption modulator, often for high-speed transmission.",
    "PIN photodiode": "Photodetector with p-type, intrinsic and n-type regions that converts received light into current.",
    "avalanche photodiode (APD)": "Photodetector using avalanche multiplication to provide internal gain, with associated noise and bias requirements.",
    "optical engine": "Integrated assembly performing optical transmit/receive conversion, sometimes positioned near a host ASIC.",
    "active optical cable (AOC)": "Cable assembly with integrated optical transceivers at its ends, usually presenting electrical host interfaces.",
    "direct attach copper (DAC)": "Short-reach electrical cable assembly connecting compatible host ports without optical conversion.",
    "linear pluggable optics (LPO)": "Pluggable optical architecture relying more on host signal processing and avoiding a full module DSP retiming stage.",
    "co-packaged optics (CPO)": "Architecture integrating optical engines near or within a switch or compute package to shorten high-speed electrical paths.",
    "optical modulation amplitude (OMA)": "Difference between specified optical power levels in a modulated signal; exact definition depends on the modulation standard.",
    "extinction ratio": "Ratio between specified optical high and low levels of an intensity-modulated signal.",
    "transmitter and dispersion eye closure quaternary (TDECQ)": "PAM4 optical transmitter quality metric expressing penalties relative to a defined reference receiver and test procedure.",
    "bit rate": "Number of bits transmitted per second, distinguished from symbol rate and usable payload throughput.",
    "short-reach optics (SR)": "Ethernet optical reach designation commonly associated with multimode fiber; exact lane count, wavelength and reach depend on the PMD.",
    "long-reach optics (LR)": "Ethernet optical reach designation commonly associated with single-mode fiber; exact reach and wavelength depend on the PMD.",
    "extended-reach optics (ER)": "Ethernet optical reach designation for longer specified links; consult the exact PMD rather than assuming one universal distance.",
    "DR optics": "Ethernet PMD designation used for specified short-distance single-mode optical interfaces, often parallel or lane-based.",
    "FR optics": "Ethernet PMD designation used for specified single-mode optical interfaces with a reach between applicable DR and LR variants.",
    "optical physical medium dependent (PMD) sublayer": "Ethernet physical-layer sublayer defining medium-specific signaling and optical interface requirements; distinct from polarization mode dispersion.",
    "GPON": "Gigabit-capable passive optical network family specified by ITU-T G.984 series.",
    "XGS-PON": "Symmetric nominal 10 Gb/s passive optical network specified by ITU-T G.9807.1.",
    "SFP Plus (SFP+)": "Enhanced SFP form factor commonly used for 10 Gb/s interfaces; unlike original SFP it is designed for higher signaling rates, with actual host and module compatibility dependent on specifications."
}
LEXICON_67_METADATA = {
    "fiber optic cable": {
        "category": "Fiber optics — Fiber fundamentals and safety",
        "source_title": "OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "total internal reflection": {
        "category": "Fiber optics — Fiber fundamentals and safety",
        "source_title": "OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "refractive index": {
        "category": "Fiber optics — Fiber fundamentals and safety",
        "source_title": "OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "critical angle": {
        "category": "Fiber optics — Fiber fundamentals and safety",
        "source_title": "OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "numerical aperture (NA)": {
        "category": "Fiber optics — Fiber fundamentals and safety",
        "source_title": "OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "fiber coating": {
        "category": "Fiber optics — Fiber fundamentals and safety",
        "source_title": "OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "fiber buffer": {
        "category": "Fiber optics — Fiber fundamentals and safety",
        "source_title": "OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "fiber jacket": {
        "category": "Fiber optics — Fiber fundamentals and safety",
        "source_title": "OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "fiber strength member": {
        "category": "Fiber optics — Fiber fundamentals and safety",
        "source_title": "OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "invisible laser radiation": {
        "category": "Fiber optics — Fiber fundamentals and safety",
        "source_title": "OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "fiber shard": {
        "category": "Fiber optics — Fiber fundamentals and safety",
        "source_title": "OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "inspect-clean-inspect": {
        "category": "Fiber optics — Fiber fundamentals and safety",
        "source_title": "OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "fiber inspection probe": {
        "category": "Fiber optics — Fiber fundamentals and safety",
        "source_title": "OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "optical power meter (OPM)": {
        "category": "Fiber optics — Optical power measurement",
        "source_title": "OSFOTC.002: Optical Power Meter Basics — dBm, Wavelength, Reference Levels, and Receive Power",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-002-optical-power-meter-basics-dbm-wavelength-reference-levels-receive-power/"
    },
    "optical light source (OLS)": {
        "category": "Fiber optics — Optical power measurement",
        "source_title": "OSFOTC.002: Optical Power Meter Basics — dBm, Wavelength, Reference Levels, and Receive Power",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-002-optical-power-meter-basics-dbm-wavelength-reference-levels-receive-power/"
    },
    "decibel (dB)": {
        "category": "Fiber optics — Optical power measurement",
        "source_title": "OSFOTC.002: Optical Power Meter Basics — dBm, Wavelength, Reference Levels, and Receive Power",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-002-optical-power-meter-basics-dbm-wavelength-reference-levels-receive-power/"
    },
    "optical wavelength": {
        "category": "Fiber optics — Optical power measurement",
        "source_title": "OSFOTC.002: Optical Power Meter Basics — dBm, Wavelength, Reference Levels, and Receive Power",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-002-optical-power-meter-basics-dbm-wavelength-reference-levels-receive-power/"
    },
    "nanometer (nm)": {
        "category": "Fiber optics — Optical power measurement",
        "source_title": "OSFOTC.002: Optical Power Meter Basics — dBm, Wavelength, Reference Levels, and Receive Power",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-002-optical-power-meter-basics-dbm-wavelength-reference-levels-receive-power/"
    },
    "receive optical power (Rx power)": {
        "category": "Fiber optics — Optical power measurement",
        "source_title": "OSFOTC.002: Optical Power Meter Basics — dBm, Wavelength, Reference Levels, and Receive Power",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-002-optical-power-meter-basics-dbm-wavelength-reference-levels-receive-power/"
    },
    "transmit optical power (Tx power)": {
        "category": "Fiber optics — Optical power measurement",
        "source_title": "OSFOTC.002: Optical Power Meter Basics — dBm, Wavelength, Reference Levels, and Receive Power",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-002-optical-power-meter-basics-dbm-wavelength-reference-levels-receive-power/"
    },
    "optical reference level": {
        "category": "Fiber optics — Optical power measurement",
        "source_title": "OSFOTC.002: Optical Power Meter Basics — dBm, Wavelength, Reference Levels, and Receive Power",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-002-optical-power-meter-basics-dbm-wavelength-reference-levels-receive-power/"
    },
    "wavelength calibration": {
        "category": "Fiber optics — Optical power measurement",
        "source_title": "OSFOTC.002: Optical Power Meter Basics — dBm, Wavelength, Reference Levels, and Receive Power",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-002-optical-power-meter-basics-dbm-wavelength-reference-levels-receive-power/"
    },
    "Fresnel reflection": {
        "category": "Fiber optics — OTDR testing",
        "source_title": "OSFOTC.003: OTDR Field Testing — Launch/Receive Fibers, Range, Pulse Width, Events, Dead Zones, and Fault Location",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfotc-003-otdr-field-testing-launch-receive-fibers-range-pulse-width-events-dead-zones-fault-location/"
    },
    "receive fiber": {
        "category": "Fiber optics — OTDR testing",
        "source_title": "OSFOTC.003: OTDR Field Testing — Launch/Receive Fibers, Range, Pulse Width, Events, Dead Zones, and Fault Location",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfotc-003-otdr-field-testing-launch-receive-fibers-range-pulse-width-events-dead-zones-fault-location/"
    },
    "OTDR pulse width": {
        "category": "Fiber optics — OTDR testing",
        "source_title": "OSFOTC.003: OTDR Field Testing — Launch/Receive Fibers, Range, Pulse Width, Events, Dead Zones, and Fault Location",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfotc-003-otdr-field-testing-launch-receive-fibers-range-pulse-width-events-dead-zones-fault-location/"
    },
    "OTDR range": {
        "category": "Fiber optics — OTDR testing",
        "source_title": "OSFOTC.003: OTDR Field Testing — Launch/Receive Fibers, Range, Pulse Width, Events, Dead Zones, and Fault Location",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfotc-003-otdr-field-testing-launch-receive-fibers-range-pulse-width-events-dead-zones-fault-location/"
    },
    "OTDR event": {
        "category": "Fiber optics — OTDR testing",
        "source_title": "OSFOTC.003: OTDR Field Testing — Launch/Receive Fibers, Range, Pulse Width, Events, Dead Zones, and Fault Location",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfotc-003-otdr-field-testing-launch-receive-fibers-range-pulse-width-events-dead-zones-fault-location/"
    },
    "event dead zone": {
        "category": "Fiber optics — OTDR testing",
        "source_title": "OSFOTC.003: OTDR Field Testing — Launch/Receive Fibers, Range, Pulse Width, Events, Dead Zones, and Fault Location",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfotc-003-otdr-field-testing-launch-receive-fibers-range-pulse-width-events-dead-zones-fault-location/"
    },
    "attenuation dead zone": {
        "category": "Fiber optics — OTDR testing",
        "source_title": "OSFOTC.003: OTDR Field Testing — Launch/Receive Fibers, Range, Pulse Width, Events, Dead Zones, and Fault Location",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfotc-003-otdr-field-testing-launch-receive-fibers-range-pulse-width-events-dead-zones-fault-location/"
    },
    "OTDR dynamic range": {
        "category": "Fiber optics — OTDR testing",
        "source_title": "OSFOTC.003: OTDR Field Testing — Launch/Receive Fibers, Range, Pulse Width, Events, Dead Zones, and Fault Location",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfotc-003-otdr-field-testing-launch-receive-fibers-range-pulse-width-events-dead-zones-fault-location/"
    },
    "fiber group index": {
        "category": "Fiber optics — OTDR testing",
        "source_title": "OSFOTC.003: OTDR Field Testing — Launch/Receive Fibers, Range, Pulse Width, Events, Dead Zones, and Fault Location",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfotc-003-otdr-field-testing-launch-receive-fibers-range-pulse-width-events-dead-zones-fault-location/"
    },
    "OTDR trace": {
        "category": "Fiber optics — OTDR testing",
        "source_title": "OSFOTC.003: OTDR Field Testing — Launch/Receive Fibers, Range, Pulse Width, Events, Dead Zones, and Fault Location",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfotc-003-otdr-field-testing-launch-receive-fibers-range-pulse-width-events-dead-zones-fault-location/"
    },
    "OTDR event table": {
        "category": "Fiber optics — OTDR testing",
        "source_title": "OSFOTC.003: OTDR Field Testing — Launch/Receive Fibers, Range, Pulse Width, Events, Dead Zones, and Fault Location",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfotc-003-otdr-field-testing-launch-receive-fibers-range-pulse-width-events-dead-zones-fault-location/"
    },
    "reflective event": {
        "category": "Fiber optics — OTDR testing",
        "source_title": "OSFOTC.003: OTDR Field Testing — Launch/Receive Fibers, Range, Pulse Width, Events, Dead Zones, and Fault Location",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfotc-003-otdr-field-testing-launch-receive-fibers-range-pulse-width-events-dead-zones-fault-location/"
    },
    "nonreflective event": {
        "category": "Fiber optics — OTDR testing",
        "source_title": "OSFOTC.003: OTDR Field Testing — Launch/Receive Fibers, Range, Pulse Width, Events, Dead Zones, and Fault Location",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfotc-003-otdr-field-testing-launch-receive-fibers-range-pulse-width-events-dead-zones-fault-location/"
    },
    "fiber connector ferrule": {
        "category": "Fiber optics — Connectors and polarity",
        "source_title": "OSFOTC.004: Fiber Connector Types and Polarity — LC, SC, UPC/APC, MPO/MTP, Tx/Rx, and VFL Verification",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfotc-004-fiber-connector-types-polarity-lc-sc-upc-apc-mpo-mtp-tx-rx-vfl-verification/"
    },
    "fiber adapter": {
        "category": "Fiber optics — Connectors and polarity",
        "source_title": "OSFOTC.004: Fiber Connector Types and Polarity — LC, SC, UPC/APC, MPO/MTP, Tx/Rx, and VFL Verification",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfotc-004-fiber-connector-types-polarity-lc-sc-upc-apc-mpo-mtp-tx-rx-vfl-verification/"
    },
    "physical contact (PC) polish": {
        "category": "Fiber optics — Connectors and polarity",
        "source_title": "OSFOTC.004: Fiber Connector Types and Polarity — LC, SC, UPC/APC, MPO/MTP, Tx/Rx, and VFL Verification",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfotc-004-fiber-connector-types-polarity-lc-sc-upc-apc-mpo-mtp-tx-rx-vfl-verification/"
    },
    "ultra physical contact (UPC)": {
        "category": "Fiber optics — Connectors and polarity",
        "source_title": "OSFOTC.004: Fiber Connector Types and Polarity — LC, SC, UPC/APC, MPO/MTP, Tx/Rx, and VFL Verification",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfotc-004-fiber-connector-types-polarity-lc-sc-upc-apc-mpo-mtp-tx-rx-vfl-verification/"
    },
    "angled physical contact (APC)": {
        "category": "Fiber optics — Connectors and polarity",
        "source_title": "OSFOTC.004: Fiber Connector Types and Polarity — LC, SC, UPC/APC, MPO/MTP, Tx/Rx, and VFL Verification",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfotc-004-fiber-connector-types-polarity-lc-sc-upc-apc-mpo-mtp-tx-rx-vfl-verification/"
    },
    "MTP connector": {
        "category": "Fiber optics — Connectors and polarity",
        "source_title": "OSFOTC.004: Fiber Connector Types and Polarity — LC, SC, UPC/APC, MPO/MTP, Tx/Rx, and VFL Verification",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfotc-004-fiber-connector-types-polarity-lc-sc-upc-apc-mpo-mtp-tx-rx-vfl-verification/"
    },
    "MPO guide pins": {
        "category": "Fiber optics — Connectors and polarity",
        "source_title": "OSFOTC.004: Fiber Connector Types and Polarity — LC, SC, UPC/APC, MPO/MTP, Tx/Rx, and VFL Verification",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfotc-004-fiber-connector-types-polarity-lc-sc-upc-apc-mpo-mtp-tx-rx-vfl-verification/"
    },
    "connector key orientation": {
        "category": "Fiber optics — Connectors and polarity",
        "source_title": "OSFOTC.004: Fiber Connector Types and Polarity — LC, SC, UPC/APC, MPO/MTP, Tx/Rx, and VFL Verification",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfotc-004-fiber-connector-types-polarity-lc-sc-upc-apc-mpo-mtp-tx-rx-vfl-verification/"
    },
    "fiber polarity": {
        "category": "Fiber optics — Connectors and polarity",
        "source_title": "OSFOTC.004: Fiber Connector Types and Polarity — LC, SC, UPC/APC, MPO/MTP, Tx/Rx, and VFL Verification",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfotc-004-fiber-connector-types-polarity-lc-sc-upc-apc-mpo-mtp-tx-rx-vfl-verification/"
    },
    "fiber duplex pair": {
        "category": "Fiber optics — Connectors and polarity",
        "source_title": "OSFOTC.004: Fiber Connector Types and Polarity — LC, SC, UPC/APC, MPO/MTP, Tx/Rx, and VFL Verification",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfotc-004-fiber-connector-types-polarity-lc-sc-upc-apc-mpo-mtp-tx-rx-vfl-verification/"
    },
    "optical loss test set (OLTS)": {
        "category": "Fiber optics — Loss testing",
        "source_title": "OSFOTC.005: Optical Loss Testing Workflow — Inspect, Clean, Reference, Test, Record, and Troubleshoot",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfotc-005-optical-loss-testing-workflow-inspect-clean-reference-test-record-troubleshoot/"
    },
    "test reference cord (TRC)": {
        "category": "Fiber optics — Loss testing",
        "source_title": "OSFOTC.005: Optical Loss Testing Workflow — Inspect, Clean, Reference, Test, Record, and Troubleshoot",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfotc-005-optical-loss-testing-workflow-inspect-clean-reference-test-record-troubleshoot/"
    },
    "one-cord reference method": {
        "category": "Fiber optics — Loss testing",
        "source_title": "OSFOTC.005: Optical Loss Testing Workflow — Inspect, Clean, Reference, Test, Record, and Troubleshoot",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfotc-005-optical-loss-testing-workflow-inspect-clean-reference-test-record-troubleshoot/"
    },
    "two-cord reference method": {
        "category": "Fiber optics — Loss testing",
        "source_title": "OSFOTC.005: Optical Loss Testing Workflow — Inspect, Clean, Reference, Test, Record, and Troubleshoot",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfotc-005-optical-loss-testing-workflow-inspect-clean-reference-test-record-troubleshoot/"
    },
    "three-cord reference method": {
        "category": "Fiber optics — Loss testing",
        "source_title": "OSFOTC.005: Optical Loss Testing Workflow — Inspect, Clean, Reference, Test, Record, and Troubleshoot",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfotc-005-optical-loss-testing-workflow-inspect-clean-reference-test-record-troubleshoot/"
    },
    "reference verification": {
        "category": "Fiber optics — Loss testing",
        "source_title": "OSFOTC.005: Optical Loss Testing Workflow — Inspect, Clean, Reference, Test, Record, and Troubleshoot",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfotc-005-optical-loss-testing-workflow-inspect-clean-reference-test-record-troubleshoot/"
    },
    "fiber link acceptance limit": {
        "category": "Fiber optics — Loss testing",
        "source_title": "OSFOTC.005: Optical Loss Testing Workflow — Inspect, Clean, Reference, Test, Record, and Troubleshoot",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfotc-005-optical-loss-testing-workflow-inspect-clean-reference-test-record-troubleshoot/"
    },
    "fiber test uncertainty": {
        "category": "Fiber optics — Loss testing",
        "source_title": "OSFOTC.005: Optical Loss Testing Workflow — Inspect, Clean, Reference, Test, Record, and Troubleshoot",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfotc-005-optical-loss-testing-workflow-inspect-clean-reference-test-record-troubleshoot/"
    },
    "fusion splice": {
        "category": "Fiber optics — Fusion splicing",
        "source_title": "OSFOTC.006: Fiber Fusion Splicing — Strip, Clean, Cleave, Splice, Protect, and Test",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfotc-006-fiber-fusion-splicing-strip-clean-cleave-splice-protect-test/"
    },
    "mechanical splice": {
        "category": "Fiber optics — Fusion splicing",
        "source_title": "OSFOTC.006: Fiber Fusion Splicing — Strip, Clean, Cleave, Splice, Protect, and Test",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfotc-006-fiber-fusion-splicing-strip-clean-cleave-splice-protect-test/"
    },
    "fusion splicer": {
        "category": "Fiber optics — Fusion splicing",
        "source_title": "OSFOTC.006: Fiber Fusion Splicing — Strip, Clean, Cleave, Splice, Protect, and Test",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfotc-006-fiber-fusion-splicing-strip-clean-cleave-splice-protect-test/"
    },
    "fiber cleaver": {
        "category": "Fiber optics — Fusion splicing",
        "source_title": "OSFOTC.006: Fiber Fusion Splicing — Strip, Clean, Cleave, Splice, Protect, and Test",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfotc-006-fiber-fusion-splicing-strip-clean-cleave-splice-protect-test/"
    },
    "cleave angle": {
        "category": "Fiber optics — Fusion splicing",
        "source_title": "OSFOTC.006: Fiber Fusion Splicing — Strip, Clean, Cleave, Splice, Protect, and Test",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfotc-006-fiber-fusion-splicing-strip-clean-cleave-splice-protect-test/"
    },
    "core alignment splicer": {
        "category": "Fiber optics — Fusion splicing",
        "source_title": "OSFOTC.006: Fiber Fusion Splicing — Strip, Clean, Cleave, Splice, Protect, and Test",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfotc-006-fiber-fusion-splicing-strip-clean-cleave-splice-protect-test/"
    },
    "cladding alignment splicer": {
        "category": "Fiber optics — Fusion splicing",
        "source_title": "OSFOTC.006: Fiber Fusion Splicing — Strip, Clean, Cleave, Splice, Protect, and Test",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfotc-006-fiber-fusion-splicing-strip-clean-cleave-splice-protect-test/"
    },
    "splice protection sleeve": {
        "category": "Fiber optics — Fusion splicing",
        "source_title": "OSFOTC.006: Fiber Fusion Splicing — Strip, Clean, Cleave, Splice, Protect, and Test",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfotc-006-fiber-fusion-splicing-strip-clean-cleave-splice-protect-test/"
    },
    "splice loss estimate": {
        "category": "Fiber optics — Fusion splicing",
        "source_title": "OSFOTC.006: Fiber Fusion Splicing — Strip, Clean, Cleave, Splice, Protect, and Test",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfotc-006-fiber-fusion-splicing-strip-clean-cleave-splice-protect-test/"
    },
    "minimum bend radius": {
        "category": "Fiber optics — Cable installation",
        "source_title": "OSFOTC.007: Fiber Cable Installation and Routing — Bend Radius, Pulling Tension, Conduit, Trays, Slack, and Acceptance",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfotc-007-fiber-cable-installation-routing-bend-radius-pulling-tension-conduit-trays-slack-acceptance/"
    },
    "pulling tension": {
        "category": "Fiber optics — Cable installation",
        "source_title": "OSFOTC.007: Fiber Cable Installation and Routing — Bend Radius, Pulling Tension, Conduit, Trays, Slack, and Acceptance",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfotc-007-fiber-cable-installation-routing-bend-radius-pulling-tension-conduit-trays-slack-acceptance/"
    },
    "crush resistance": {
        "category": "Fiber optics — Cable installation",
        "source_title": "OSFOTC.007: Fiber Cable Installation and Routing — Bend Radius, Pulling Tension, Conduit, Trays, Slack, and Acceptance",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfotc-007-fiber-cable-installation-routing-bend-radius-pulling-tension-conduit-trays-slack-acceptance/"
    },
    "fiber slack loop": {
        "category": "Fiber optics — Cable installation",
        "source_title": "OSFOTC.007: Fiber Cable Installation and Routing — Bend Radius, Pulling Tension, Conduit, Trays, Slack, and Acceptance",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfotc-007-fiber-cable-installation-routing-bend-radius-pulling-tension-conduit-trays-slack-acceptance/"
    },
    "fiber cable tray": {
        "category": "Fiber optics — Cable installation",
        "source_title": "OSFOTC.007: Fiber Cable Installation and Routing — Bend Radius, Pulling Tension, Conduit, Trays, Slack, and Acceptance",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfotc-007-fiber-cable-installation-routing-bend-radius-pulling-tension-conduit-trays-slack-acceptance/"
    },
    "innerduct": {
        "category": "Fiber optics — Cable installation",
        "source_title": "OSFOTC.007: Fiber Cable Installation and Routing — Bend Radius, Pulling Tension, Conduit, Trays, Slack, and Acceptance",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfotc-007-fiber-cable-installation-routing-bend-radius-pulling-tension-conduit-trays-slack-acceptance/"
    },
    "pulling grip": {
        "category": "Fiber optics — Cable installation",
        "source_title": "OSFOTC.007: Fiber Cable Installation and Routing — Bend Radius, Pulling Tension, Conduit, Trays, Slack, and Acceptance",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfotc-007-fiber-cable-installation-routing-bend-radius-pulling-tension-conduit-trays-slack-acceptance/"
    },
    "fiber continuity test": {
        "category": "Fiber optics — Troubleshooting",
        "source_title": "OSFOTC.008: Fiber Troubleshooting and Restoration",
        "source_url": "https://bitcoinversus.tech/2026/10/11/osfotc-008-fiber-troubleshooting-restoration/"
    },
    "fiber fault isolation": {
        "category": "Fiber optics — Troubleshooting",
        "source_title": "OSFOTC.008: Fiber Troubleshooting and Restoration",
        "source_url": "https://bitcoinversus.tech/2026/10/11/osfotc-008-fiber-troubleshooting-restoration/"
    },
    "fiber restoration": {
        "category": "Fiber optics — Troubleshooting",
        "source_title": "OSFOTC.008: Fiber Troubleshooting and Restoration",
        "source_url": "https://bitcoinversus.tech/2026/10/11/osfotc-008-fiber-troubleshooting-restoration/"
    },
    "baseline OTDR trace": {
        "category": "Fiber optics — Troubleshooting",
        "source_title": "OSFOTC.008: Fiber Troubleshooting and Restoration",
        "source_url": "https://bitcoinversus.tech/2026/10/11/osfotc-008-fiber-troubleshooting-restoration/"
    },
    "fiber link loss change": {
        "category": "Fiber optics — Troubleshooting",
        "source_title": "OSFOTC.008: Fiber Troubleshooting and Restoration",
        "source_url": "https://bitcoinversus.tech/2026/10/11/osfotc-008-fiber-troubleshooting-restoration/"
    },
    "fiber optic link certification": {
        "category": "Fiber optics — Certification",
        "source_title": "OSFOTC.009: Fiber Optic Link Testing and Certification",
        "source_url": "https://bitcoinversus.tech/2026/10/12/osfotc-009-fiber-optic-link-testing-certification/"
    },
    "Tier 1 fiber testing": {
        "category": "Fiber optics — Certification",
        "source_title": "OSFOTC.009: Fiber Optic Link Testing and Certification",
        "source_url": "https://bitcoinversus.tech/2026/10/12/osfotc-009-fiber-optic-link-testing-certification/"
    },
    "Tier 2 fiber testing": {
        "category": "Fiber optics — Certification",
        "source_title": "OSFOTC.009: Fiber Optic Link Testing and Certification",
        "source_url": "https://bitcoinversus.tech/2026/10/12/osfotc-009-fiber-optic-link-testing-certification/"
    },
    "fiber test report": {
        "category": "Fiber optics — Certification",
        "source_title": "OSFOTC.009: Fiber Optic Link Testing and Certification",
        "source_url": "https://bitcoinversus.tech/2026/10/12/osfotc-009-fiber-optic-link-testing-certification/"
    },
    "optical transceiver": {
        "category": "Fiber optics — Transceiver handling",
        "source_title": "OSFOTC.010: Optical Transceiver Installation and Troubleshooting",
        "source_url": "https://bitcoinversus.tech/2026/10/13/osfotc-010-optical-transceiver-installation-troubleshooting/"
    },
    "transceiver hot plugging": {
        "category": "Fiber optics — Transceiver handling",
        "source_title": "OSFOTC.010: Optical Transceiver Installation and Troubleshooting",
        "source_url": "https://bitcoinversus.tech/2026/10/13/osfotc-010-optical-transceiver-installation-troubleshooting/"
    },
    "transceiver seating": {
        "category": "Fiber optics — Transceiver handling",
        "source_title": "OSFOTC.010: Optical Transceiver Installation and Troubleshooting",
        "source_url": "https://bitcoinversus.tech/2026/10/13/osfotc-010-optical-transceiver-installation-troubleshooting/"
    },
    "optical module compatibility": {
        "category": "Fiber optics — Transceiver handling",
        "source_title": "OSFOTC.010: Optical Transceiver Installation and Troubleshooting",
        "source_url": "https://bitcoinversus.tech/2026/10/13/osfotc-010-optical-transceiver-installation-troubleshooting/"
    },
    "loss of signal (LOS)": {
        "category": "Fiber optics — Transceiver handling",
        "source_title": "OSFOTC.010: Optical Transceiver Installation and Troubleshooting",
        "source_url": "https://bitcoinversus.tech/2026/10/13/osfotc-010-optical-transceiver-installation-troubleshooting/"
    },
    "digital diagnostic monitoring (DDM)": {
        "category": "Fiber optics — Transceiver handling",
        "source_title": "OSFOTC.010: Optical Transceiver Installation and Troubleshooting",
        "source_url": "https://bitcoinversus.tech/2026/10/13/osfotc-010-optical-transceiver-installation-troubleshooting/"
    },
    "optical distribution frame (ODF)": {
        "category": "Fiber optics — Fiber distribution",
        "source_title": "OSFOTC.011: Fiber Patch Panels and ODF Management",
        "source_url": "https://bitcoinversus.tech/2026/10/14/osfotc-011-fiber-patch-panels-odf-management/"
    },
    "fiber patch panel": {
        "category": "Fiber optics — Fiber distribution",
        "source_title": "OSFOTC.011: Fiber Patch Panels and ODF Management",
        "source_url": "https://bitcoinversus.tech/2026/10/14/osfotc-011-fiber-patch-panels-odf-management/"
    },
    "fiber cassette": {
        "category": "Fiber optics — Fiber distribution",
        "source_title": "OSFOTC.011: Fiber Patch Panels and ODF Management",
        "source_url": "https://bitcoinversus.tech/2026/10/14/osfotc-011-fiber-patch-panels-odf-management/"
    },
    "fiber pigtail": {
        "category": "Fiber optics — Fiber distribution",
        "source_title": "OSFOTC.011: Fiber Patch Panels and ODF Management",
        "source_url": "https://bitcoinversus.tech/2026/10/14/osfotc-011-fiber-patch-panels-odf-management/"
    },
    "fiber trunk cable": {
        "category": "Fiber optics — Fiber distribution",
        "source_title": "OSFOTC.011: Fiber Patch Panels and ODF Management",
        "source_url": "https://bitcoinversus.tech/2026/10/14/osfotc-011-fiber-patch-panels-odf-management/"
    },
    "fiber cross-connect": {
        "category": "Fiber optics — Fiber distribution",
        "source_title": "OSFOTC.011: Fiber Patch Panels and ODF Management",
        "source_url": "https://bitcoinversus.tech/2026/10/14/osfotc-011-fiber-patch-panels-odf-management/"
    },
    "fiber port labeling": {
        "category": "Fiber optics — Fiber distribution",
        "source_title": "OSFOTC.011: Fiber Patch Panels and ODF Management",
        "source_url": "https://bitcoinversus.tech/2026/10/14/osfotc-011-fiber-patch-panels-odf-management/"
    },
    "fiber end face": {
        "category": "Fiber optics — Connector inspection",
        "source_title": "OSFOTC.012: Fiber Connector End-Face Inspection and IEC Pass/Fail Grading",
        "source_url": "https://bitcoinversus.tech/2026/10/25/osfotc-012-fiber-connector-endface-inspection-iec-pass-fail/"
    },
    "connector contamination": {
        "category": "Fiber optics — Connector inspection",
        "source_title": "OSFOTC.012: Fiber Connector End-Face Inspection and IEC Pass/Fail Grading",
        "source_url": "https://bitcoinversus.tech/2026/10/25/osfotc-012-fiber-connector-endface-inspection-iec-pass-fail/"
    },
    "end-face scratch": {
        "category": "Fiber optics — Connector inspection",
        "source_title": "OSFOTC.012: Fiber Connector End-Face Inspection and IEC Pass/Fail Grading",
        "source_url": "https://bitcoinversus.tech/2026/10/25/osfotc-012-fiber-connector-endface-inspection-iec-pass-fail/"
    },
    "IEC 61300-3-35": {
        "category": "Fiber optics — Connector inspection",
        "source_title": "OSFOTC.012: Fiber Connector End-Face Inspection and IEC Pass/Fail Grading",
        "source_url": "https://bitcoinversus.tech/2026/10/25/osfotc-012-fiber-connector-endface-inspection-iec-pass-fail/"
    },
    "fiber inspection zone": {
        "category": "Fiber optics — Connector inspection",
        "source_title": "OSFOTC.012: Fiber Connector End-Face Inspection and IEC Pass/Fail Grading",
        "source_url": "https://bitcoinversus.tech/2026/10/25/osfotc-012-fiber-connector-endface-inspection-iec-pass-fail/"
    },
    "connector pass/fail grading": {
        "category": "Fiber optics — Connector inspection",
        "source_title": "OSFOTC.012: Fiber Connector End-Face Inspection and IEC Pass/Fail Grading",
        "source_url": "https://bitcoinversus.tech/2026/10/25/osfotc-012-fiber-connector-endface-inspection-iec-pass-fail/"
    },
    "splice tray": {
        "category": "Fiber optics — Splice closures",
        "source_title": "OSFOTC.013: Fiber Splice Tray and Closure Acceptance — Routing, Seals, and Handoff",
        "source_url": "https://bitcoinversus.tech/2026/10/27/osfotc-013-fiber-splice-tray-closure-acceptance/"
    },
    "fiber splice closure": {
        "category": "Fiber optics — Splice closures",
        "source_title": "OSFOTC.013: Fiber Splice Tray and Closure Acceptance — Routing, Seals, and Handoff",
        "source_url": "https://bitcoinversus.tech/2026/10/27/osfotc-013-fiber-splice-tray-closure-acceptance/"
    },
    "cable entry seal": {
        "category": "Fiber optics — Splice closures",
        "source_title": "OSFOTC.013: Fiber Splice Tray and Closure Acceptance — Routing, Seals, and Handoff",
        "source_url": "https://bitcoinversus.tech/2026/10/27/osfotc-013-fiber-splice-tray-closure-acceptance/"
    },
    "fiber routing channel": {
        "category": "Fiber optics — Splice closures",
        "source_title": "OSFOTC.013: Fiber Splice Tray and Closure Acceptance — Routing, Seals, and Handoff",
        "source_url": "https://bitcoinversus.tech/2026/10/27/osfotc-013-fiber-splice-tray-closure-acceptance/"
    },
    "splice closure acceptance": {
        "category": "Fiber optics — Splice closures",
        "source_title": "OSFOTC.013: Fiber Splice Tray and Closure Acceptance — Routing, Seals, and Handoff",
        "source_url": "https://bitcoinversus.tech/2026/10/27/osfotc-013-fiber-splice-tray-closure-acceptance/"
    },
    "live fiber identifier (LFI)": {
        "category": "Fiber optics — Live fiber identification",
        "source_title": "OSFOTC.014: Live-Fiber Identification — Signal Detection, Optical Tones, and Non-Disruptive Tracing",
        "source_url": "https://bitcoinversus.tech/2026/10/29/osfotc-014-live-fiber-identification-signal-detection-optical-tones-non-disruptive-tracing/"
    },
    "optical identification tone": {
        "category": "Fiber optics — Live fiber identification",
        "source_title": "OSFOTC.014: Live-Fiber Identification — Signal Detection, Optical Tones, and Non-Disruptive Tracing",
        "source_url": "https://bitcoinversus.tech/2026/10/29/osfotc-014-live-fiber-identification-signal-detection-optical-tones-non-disruptive-tracing/"
    },
    "live-fiber detection": {
        "category": "Fiber optics — Live fiber identification",
        "source_title": "OSFOTC.014: Live-Fiber Identification — Signal Detection, Optical Tones, and Non-Disruptive Tracing",
        "source_url": "https://bitcoinversus.tech/2026/10/29/osfotc-014-live-fiber-identification-signal-detection-optical-tones-non-disruptive-tracing/"
    },
    "non-disruptive fiber tracing": {
        "category": "Fiber optics — Live fiber identification",
        "source_title": "OSFOTC.014: Live-Fiber Identification — Signal Detection, Optical Tones, and Non-Disruptive Tracing",
        "source_url": "https://bitcoinversus.tech/2026/10/29/osfotc-014-live-fiber-identification-signal-detection-optical-tones-non-disruptive-tracing/"
    },
    "passive optical network (PON)": {
        "category": "Fiber optics — Passive optical networks",
        "source_title": "OSFOTC.015: Passive Optical Splitter Field Testing — PON Power, Loss Budgets and OTDR Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/31/osfotc-015-passive-optical-splitter-field-testing-pon-power-otdr/"
    },
    "optical line terminal (OLT)": {
        "category": "Fiber optics — Passive optical networks",
        "source_title": "OSFOTC.015: Passive Optical Splitter Field Testing — PON Power, Loss Budgets and OTDR Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/31/osfotc-015-passive-optical-splitter-field-testing-pon-power-otdr/"
    },
    "optical network unit (ONU)": {
        "category": "Fiber optics — Passive optical networks",
        "source_title": "OSFOTC.015: Passive Optical Splitter Field Testing — PON Power, Loss Budgets and OTDR Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/31/osfotc-015-passive-optical-splitter-field-testing-pon-power-otdr/"
    },
    "passive optical splitter": {
        "category": "Fiber optics — Passive optical networks",
        "source_title": "OSFOTC.015: Passive Optical Splitter Field Testing — PON Power, Loss Budgets and OTDR Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/31/osfotc-015-passive-optical-splitter-field-testing-pon-power-otdr/"
    },
    "split ratio": {
        "category": "Fiber optics — Passive optical networks",
        "source_title": "OSFOTC.015: Passive Optical Splitter Field Testing — PON Power, Loss Budgets and OTDR Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/31/osfotc-015-passive-optical-splitter-field-testing-pon-power-otdr/"
    },
    "splitter excess loss": {
        "category": "Fiber optics — Passive optical networks",
        "source_title": "OSFOTC.015: Passive Optical Splitter Field Testing — PON Power, Loss Budgets and OTDR Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/31/osfotc-015-passive-optical-splitter-field-testing-pon-power-otdr/"
    },
    "PON optical distribution network (ODN)": {
        "category": "Fiber optics — Passive optical networks",
        "source_title": "OSFOTC.015: Passive Optical Splitter Field Testing — PON Power, Loss Budgets and OTDR Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/31/osfotc-015-passive-optical-splitter-field-testing-pon-power-otdr/"
    },
    "PON downstream": {
        "category": "Fiber optics — Passive optical networks",
        "source_title": "OSFOTC.015: Passive Optical Splitter Field Testing — PON Power, Loss Budgets and OTDR Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/31/osfotc-015-passive-optical-splitter-field-testing-pon-power-otdr/"
    },
    "PON upstream": {
        "category": "Fiber optics — Passive optical networks",
        "source_title": "OSFOTC.015: Passive Optical Splitter Field Testing — PON Power, Loss Budgets and OTDR Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/31/osfotc-015-passive-optical-splitter-field-testing-pon-power-otdr/"
    },
    "macrobending": {
        "category": "Fiber optics — Bending",
        "source_title": "OSFOTC.016: Fiber Macrobend and Microbend Diagnosis — 1310/1550 nm OTDR Comparisons",
        "source_url": "https://bitcoinversus.tech/2026/11/07/osfotc-016-fiber-macrobend-microbend-dual-wavelength-otdr-diagnosis/"
    },
    "microbending": {
        "category": "Fiber optics — Bending",
        "source_title": "OSFOTC.016: Fiber Macrobend and Microbend Diagnosis — 1310/1550 nm OTDR Comparisons",
        "source_url": "https://bitcoinversus.tech/2026/11/07/osfotc-016-fiber-macrobend-microbend-dual-wavelength-otdr-diagnosis/"
    },
    "bend-induced loss": {
        "category": "Fiber optics — Bending",
        "source_title": "OSFOTC.016: Fiber Macrobend and Microbend Diagnosis — 1310/1550 nm OTDR Comparisons",
        "source_url": "https://bitcoinversus.tech/2026/11/07/osfotc-016-fiber-macrobend-microbend-dual-wavelength-otdr-diagnosis/"
    },
    "dual-wavelength OTDR": {
        "category": "Fiber optics — Bending",
        "source_title": "OSFOTC.016: Fiber Macrobend and Microbend Diagnosis — 1310/1550 nm OTDR Comparisons",
        "source_url": "https://bitcoinversus.tech/2026/11/07/osfotc-016-fiber-macrobend-microbend-dual-wavelength-otdr-diagnosis/"
    },
    "differential event loss": {
        "category": "Fiber optics — Bending",
        "source_title": "OSFOTC.016: Fiber Macrobend and Microbend Diagnosis — 1310/1550 nm OTDR Comparisons",
        "source_url": "https://bitcoinversus.tech/2026/11/07/osfotc-016-fiber-macrobend-microbend-dual-wavelength-otdr-diagnosis/"
    },
    "MPO Type A polarity": {
        "category": "Fiber optics — MPO mapping",
        "source_title": "OSFOTC.017 — MPO/MTP Fiber Polarity: Type A, B, C and Field Verification",
        "source_url": "https://bitcoinversus.tech/2026/11/17/osfotc-017-mpo-mtp-fiber-polarity-type-a-b-c-field-verification/"
    },
    "MPO Type B polarity": {
        "category": "Fiber optics — MPO mapping",
        "source_title": "OSFOTC.017 — MPO/MTP Fiber Polarity: Type A, B, C and Field Verification",
        "source_url": "https://bitcoinversus.tech/2026/11/17/osfotc-017-mpo-mtp-fiber-polarity-type-a-b-c-field-verification/"
    },
    "MPO Type C polarity": {
        "category": "Fiber optics — MPO mapping",
        "source_title": "OSFOTC.017 — MPO/MTP Fiber Polarity: Type A, B, C and Field Verification",
        "source_url": "https://bitcoinversus.tech/2026/11/17/osfotc-017-mpo-mtp-fiber-polarity-type-a-b-c-field-verification/"
    },
    "MPO polarity test": {
        "category": "Fiber optics — MPO mapping",
        "source_title": "OSFOTC.017 — MPO/MTP Fiber Polarity: Type A, B, C and Field Verification",
        "source_url": "https://bitcoinversus.tech/2026/11/17/osfotc-017-mpo-mtp-fiber-polarity-type-a-b-c-field-verification/"
    },
    "MPO fanout": {
        "category": "Fiber optics — MPO mapping",
        "source_title": "OSFOTC.017 — MPO/MTP Fiber Polarity: Type A, B, C and Field Verification",
        "source_url": "https://bitcoinversus.tech/2026/11/17/osfotc-017-mpo-mtp-fiber-polarity-type-a-b-c-field-verification/"
    },
    "fiber color code": {
        "category": "Fiber optics — Fiber color identification",
        "source_title": "OSFOTC.018: Fiber Color Codes — Buffer Tubes, Strand Numbers and High-Count Cable Identification",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfotc-018-fiber-color-codes-buffer-tubes-strand-number-identification/"
    },
    "buffer tube": {
        "category": "Fiber optics — Fiber color identification",
        "source_title": "OSFOTC.018: Fiber Color Codes — Buffer Tubes, Strand Numbers and High-Count Cable Identification",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfotc-018-fiber-color-codes-buffer-tubes-strand-number-identification/"
    },
    "fiber strand number": {
        "category": "Fiber optics — Fiber color identification",
        "source_title": "OSFOTC.018: Fiber Color Codes — Buffer Tubes, Strand Numbers and High-Count Cable Identification",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfotc-018-fiber-color-codes-buffer-tubes-strand-number-identification/"
    },
    "high-count fiber cable": {
        "category": "Fiber optics — Fiber color identification",
        "source_title": "OSFOTC.018: Fiber Color Codes — Buffer Tubes, Strand Numbers and High-Count Cable Identification",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfotc-018-fiber-color-codes-buffer-tubes-strand-number-identification/"
    },
    "fiber ribbon": {
        "category": "Fiber optics — Fiber color identification",
        "source_title": "OSFOTC.018: Fiber Color Codes — Buffer Tubes, Strand Numbers and High-Count Cable Identification",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfotc-018-fiber-color-codes-buffer-tubes-strand-number-identification/"
    },
    "TIA-598 fiber color coding": {
        "category": "Fiber optics — Fiber color identification",
        "source_title": "OSFOTC.018: Fiber Color Codes — Buffer Tubes, Strand Numbers and High-Count Cable Identification",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfotc-018-fiber-color-codes-buffer-tubes-strand-number-identification/"
    },
    "encircled flux (EF)": {
        "category": "Fiber optics — Multimode certification",
        "source_title": "OSFOTC.019: Multimode Fiber Certification — Encircled Flux, Reference Cords and Repeatable Loss Testing",
        "source_url": "https://bitcoinversus.tech/2026/12/02/osfotc-019-multimode-fiber-certification-encircled-flux-reference-cords-loss-testing/"
    },
    "multimode launch condition": {
        "category": "Fiber optics — Multimode certification",
        "source_title": "OSFOTC.019: Multimode Fiber Certification — Encircled Flux, Reference Cords and Repeatable Loss Testing",
        "source_url": "https://bitcoinversus.tech/2026/12/02/osfotc-019-multimode-fiber-certification-encircled-flux-reference-cords-loss-testing/"
    },
    "mode-selective loss": {
        "category": "Fiber optics — Multimode certification",
        "source_title": "OSFOTC.019: Multimode Fiber Certification — Encircled Flux, Reference Cords and Repeatable Loss Testing",
        "source_url": "https://bitcoinversus.tech/2026/12/02/osfotc-019-multimode-fiber-certification-encircled-flux-reference-cords-loss-testing/"
    },
    "launch conditioning": {
        "category": "Fiber optics — Multimode certification",
        "source_title": "OSFOTC.019: Multimode Fiber Certification — Encircled Flux, Reference Cords and Repeatable Loss Testing",
        "source_url": "https://bitcoinversus.tech/2026/12/02/osfotc-019-multimode-fiber-certification-encircled-flux-reference-cords-loss-testing/"
    },
    "overfilled launch": {
        "category": "Fiber optics — Multimode certification",
        "source_title": "OSFOTC.019: Multimode Fiber Certification — Encircled Flux, Reference Cords and Repeatable Loss Testing",
        "source_url": "https://bitcoinversus.tech/2026/12/02/osfotc-019-multimode-fiber-certification-encircled-flux-reference-cords-loss-testing/"
    },
    "restricted launch": {
        "category": "Fiber optics — Multimode certification",
        "source_title": "OSFOTC.019: Multimode Fiber Certification — Encircled Flux, Reference Cords and Repeatable Loss Testing",
        "source_url": "https://bitcoinversus.tech/2026/12/02/osfotc-019-multimode-fiber-certification-encircled-flux-reference-cords-loss-testing/"
    },
    "optical link budget": {
        "category": "Fiber optics — Link budgets",
        "source_title": "OSFOEC.001: Optical Link Budget Engineering — dB, Power Budget, Loss Budget, and Design Margin",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-001-optical-link-budget-engineering-db-power-loss-design-margin/"
    },
    "optical power budget": {
        "category": "Fiber optics — Link budgets",
        "source_title": "OSFOEC.001: Optical Link Budget Engineering — dB, Power Budget, Loss Budget, and Design Margin",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-001-optical-link-budget-engineering-db-power-loss-design-margin/"
    },
    "optical loss budget": {
        "category": "Fiber optics — Link budgets",
        "source_title": "OSFOEC.001: Optical Link Budget Engineering — dB, Power Budget, Loss Budget, and Design Margin",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-001-optical-link-budget-engineering-db-power-loss-design-margin/"
    },
    "optical design margin": {
        "category": "Fiber optics — Link budgets",
        "source_title": "OSFOEC.001: Optical Link Budget Engineering — dB, Power Budget, Loss Budget, and Design Margin",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-001-optical-link-budget-engineering-db-power-loss-design-margin/"
    },
    "receiver sensitivity": {
        "category": "Fiber optics — Link budgets",
        "source_title": "OSFOEC.001: Optical Link Budget Engineering — dB, Power Budget, Loss Budget, and Design Margin",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-001-optical-link-budget-engineering-db-power-loss-design-margin/"
    },
    "receiver overload": {
        "category": "Fiber optics — Link budgets",
        "source_title": "OSFOEC.001: Optical Link Budget Engineering — dB, Power Budget, Loss Budget, and Design Margin",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-001-optical-link-budget-engineering-db-power-loss-design-margin/"
    },
    "optical attenuator": {
        "category": "Fiber optics — Link budgets",
        "source_title": "OSFOEC.001: Optical Link Budget Engineering — dB, Power Budget, Loss Budget, and Design Margin",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-001-optical-link-budget-engineering-db-power-loss-design-margin/"
    },
    "guided optical mode": {
        "category": "Fiber optics — Dispersion and modes",
        "source_title": "OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "mode field diameter (MFD)": {
        "category": "Fiber optics — Dispersion and modes",
        "source_title": "OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "modal dispersion": {
        "category": "Fiber optics — Dispersion and modes",
        "source_title": "OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "polarization mode dispersion (PMD)": {
        "category": "Fiber optics — Dispersion and modes",
        "source_title": "OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "pulse broadening": {
        "category": "Fiber optics — Dispersion and modes",
        "source_title": "OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "dispersion coefficient": {
        "category": "Fiber optics — Dispersion and modes",
        "source_title": "OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "differential group delay (DGD)": {
        "category": "Fiber optics — Dispersion and modes",
        "source_title": "OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "step-index fiber": {
        "category": "Fiber optics — Dispersion and modes",
        "source_title": "OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "graded-index fiber": {
        "category": "Fiber optics — Dispersion and modes",
        "source_title": "OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "SFP (small form-factor pluggable)": {
        "category": "Fiber optics — Optic selection",
        "source_title": "OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "SFP28": {
        "category": "Fiber optics — Optic selection",
        "source_title": "OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "QSFP (quad small form-factor pluggable)": {
        "category": "Fiber optics — Optic selection",
        "source_title": "OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "QSFP28": {
        "category": "Fiber optics — Optic selection",
        "source_title": "OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "QSFP56": {
        "category": "Fiber optics — Optic selection",
        "source_title": "OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "QSFP-DD": {
        "category": "Fiber optics — Optic selection",
        "source_title": "OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "OSFP": {
        "category": "Fiber optics — Optic selection",
        "source_title": "OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "optical reach": {
        "category": "Fiber optics — Optic selection",
        "source_title": "OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "optical interoperability": {
        "category": "Fiber optics — Optic selection",
        "source_title": "OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "parallel optics": {
        "category": "Fiber optics — Optic selection",
        "source_title": "OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "wavelength-multiplexed optics": {
        "category": "Fiber optics — Optic selection",
        "source_title": "OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "bidirectional optic (BiDi)": {
        "category": "Fiber optics — Optic selection",
        "source_title": "OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "non-return-to-zero (NRZ)": {
        "category": "Fiber optics — High-speed signaling",
        "source_title": "OSFOEC.004: High-Speed Optical Signaling — NRZ, PAM4, Symbol Rate, Eye Diagrams, BER, and FEC",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfoec-004-high-speed-optical-signaling-nrz-pam4-symbol-rate-eye-diagrams-ber-fec/"
    },
    "four-level pulse amplitude modulation (PAM4)": {
        "category": "Fiber optics — High-speed signaling",
        "source_title": "OSFOEC.004: High-Speed Optical Signaling — NRZ, PAM4, Symbol Rate, Eye Diagrams, BER, and FEC",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfoec-004-high-speed-optical-signaling-nrz-pam4-symbol-rate-eye-diagrams-ber-fec/"
    },
    "baud": {
        "category": "Fiber optics — High-speed signaling",
        "source_title": "OSFOEC.004: High-Speed Optical Signaling — NRZ, PAM4, Symbol Rate, Eye Diagrams, BER, and FEC",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfoec-004-high-speed-optical-signaling-nrz-pam4-symbol-rate-eye-diagrams-ber-fec/"
    },
    "symbol rate": {
        "category": "Fiber optics — High-speed signaling",
        "source_title": "OSFOEC.004: High-Speed Optical Signaling — NRZ, PAM4, Symbol Rate, Eye Diagrams, BER, and FEC",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfoec-004-high-speed-optical-signaling-nrz-pam4-symbol-rate-eye-diagrams-ber-fec/"
    },
    "eye diagram": {
        "category": "Fiber optics — High-speed signaling",
        "source_title": "OSFOEC.004: High-Speed Optical Signaling — NRZ, PAM4, Symbol Rate, Eye Diagrams, BER, and FEC",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfoec-004-high-speed-optical-signaling-nrz-pam4-symbol-rate-eye-diagrams-ber-fec/"
    },
    "bit error rate (BER)": {
        "category": "Fiber optics — High-speed signaling",
        "source_title": "OSFOEC.004: High-Speed Optical Signaling — NRZ, PAM4, Symbol Rate, Eye Diagrams, BER, and FEC",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfoec-004-high-speed-optical-signaling-nrz-pam4-symbol-rate-eye-diagrams-ber-fec/"
    },
    "pre-FEC BER": {
        "category": "Fiber optics — High-speed signaling",
        "source_title": "OSFOEC.004: High-Speed Optical Signaling — NRZ, PAM4, Symbol Rate, Eye Diagrams, BER, and FEC",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfoec-004-high-speed-optical-signaling-nrz-pam4-symbol-rate-eye-diagrams-ber-fec/"
    },
    "post-FEC BER": {
        "category": "Fiber optics — High-speed signaling",
        "source_title": "OSFOEC.004: High-Speed Optical Signaling — NRZ, PAM4, Symbol Rate, Eye Diagrams, BER, and FEC",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfoec-004-high-speed-optical-signaling-nrz-pam4-symbol-rate-eye-diagrams-ber-fec/"
    },
    "forward error correction (FEC)": {
        "category": "Fiber optics — High-speed signaling",
        "source_title": "OSFOEC.004: High-Speed Optical Signaling — NRZ, PAM4, Symbol Rate, Eye Diagrams, BER, and FEC",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfoec-004-high-speed-optical-signaling-nrz-pam4-symbol-rate-eye-diagrams-ber-fec/"
    },
    "intersymbol interference (ISI)": {
        "category": "Fiber optics — High-speed signaling",
        "source_title": "OSFOEC.004: High-Speed Optical Signaling — NRZ, PAM4, Symbol Rate, Eye Diagrams, BER, and FEC",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfoec-004-high-speed-optical-signaling-nrz-pam4-symbol-rate-eye-diagrams-ber-fec/"
    },
    "coarse wavelength division multiplexing (CWDM)": {
        "category": "Fiber optics — Wavelength multiplexing",
        "source_title": "OSFOEC.005: DWDM Channel Planning — ITU-T Frequency Grid, Fixed vs Flexible Slots, Channel Spacing, Mux/Demux, and Guard Bands",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfoec-005-dwdm-channel-planning-itu-frequency-grid-fixed-flexible-slots-channel-spacing-mux-demux-guard-bands/"
    },
    "dense wavelength division multiplexing (DWDM)": {
        "category": "Fiber optics — Wavelength multiplexing",
        "source_title": "OSFOEC.005: DWDM Channel Planning — ITU-T Frequency Grid, Fixed vs Flexible Slots, Channel Spacing, Mux/Demux, and Guard Bands",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfoec-005-dwdm-channel-planning-itu-frequency-grid-fixed-flexible-slots-channel-spacing-mux-demux-guard-bands/"
    },
    "optical multiplexer (mux)": {
        "category": "Fiber optics — Wavelength multiplexing",
        "source_title": "OSFOEC.005: DWDM Channel Planning — ITU-T Frequency Grid, Fixed vs Flexible Slots, Channel Spacing, Mux/Demux, and Guard Bands",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfoec-005-dwdm-channel-planning-itu-frequency-grid-fixed-flexible-slots-channel-spacing-mux-demux-guard-bands/"
    },
    "optical demultiplexer (demux)": {
        "category": "Fiber optics — Wavelength multiplexing",
        "source_title": "OSFOEC.005: DWDM Channel Planning — ITU-T Frequency Grid, Fixed vs Flexible Slots, Channel Spacing, Mux/Demux, and Guard Bands",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfoec-005-dwdm-channel-planning-itu-frequency-grid-fixed-flexible-slots-channel-spacing-mux-demux-guard-bands/"
    },
    "optical channel spacing": {
        "category": "Fiber optics — Wavelength multiplexing",
        "source_title": "OSFOEC.005: DWDM Channel Planning — ITU-T Frequency Grid, Fixed vs Flexible Slots, Channel Spacing, Mux/Demux, and Guard Bands",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfoec-005-dwdm-channel-planning-itu-frequency-grid-fixed-flexible-slots-channel-spacing-mux-demux-guard-bands/"
    },
    "ITU-T DWDM frequency grid": {
        "category": "Fiber optics — Wavelength multiplexing",
        "source_title": "OSFOEC.005: DWDM Channel Planning — ITU-T Frequency Grid, Fixed vs Flexible Slots, Channel Spacing, Mux/Demux, and Guard Bands",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfoec-005-dwdm-channel-planning-itu-frequency-grid-fixed-flexible-slots-channel-spacing-mux-demux-guard-bands/"
    },
    "flex-grid optical slot": {
        "category": "Fiber optics — Wavelength multiplexing",
        "source_title": "OSFOEC.005: DWDM Channel Planning — ITU-T Frequency Grid, Fixed vs Flexible Slots, Channel Spacing, Mux/Demux, and Guard Bands",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfoec-005-dwdm-channel-planning-itu-frequency-grid-fixed-flexible-slots-channel-spacing-mux-demux-guard-bands/"
    },
    "optical guard band": {
        "category": "Fiber optics — Wavelength multiplexing",
        "source_title": "OSFOEC.005: DWDM Channel Planning — ITU-T Frequency Grid, Fixed vs Flexible Slots, Channel Spacing, Mux/Demux, and Guard Bands",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfoec-005-dwdm-channel-planning-itu-frequency-grid-fixed-flexible-slots-channel-spacing-mux-demux-guard-bands/"
    },
    "erbium-doped fiber amplifier (EDFA)": {
        "category": "Fiber optics — Optical amplification",
        "source_title": "OSFOEC.006: Optical Amplification Engineering — EDFA, Raman, Gain, Noise Figure, OSNR, and Span Planning",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfoec-006-optical-amplification-engineering-edfa-raman-gain-noise-figure-osnr-span-planning/"
    },
    "Raman amplifier": {
        "category": "Fiber optics — Optical amplification",
        "source_title": "OSFOEC.006: Optical Amplification Engineering — EDFA, Raman, Gain, Noise Figure, OSNR, and Span Planning",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfoec-006-optical-amplification-engineering-edfa-raman-gain-noise-figure-osnr-span-planning/"
    },
    "optical gain": {
        "category": "Fiber optics — Optical amplification",
        "source_title": "OSFOEC.006: Optical Amplification Engineering — EDFA, Raman, Gain, Noise Figure, OSNR, and Span Planning",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfoec-006-optical-amplification-engineering-edfa-raman-gain-noise-figure-osnr-span-planning/"
    },
    "optical noise figure": {
        "category": "Fiber optics — Optical amplification",
        "source_title": "OSFOEC.006: Optical Amplification Engineering — EDFA, Raman, Gain, Noise Figure, OSNR, and Span Planning",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfoec-006-optical-amplification-engineering-edfa-raman-gain-noise-figure-osnr-span-planning/"
    },
    "amplified spontaneous emission (ASE)": {
        "category": "Fiber optics — Optical amplification",
        "source_title": "OSFOEC.006: Optical Amplification Engineering — EDFA, Raman, Gain, Noise Figure, OSNR, and Span Planning",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfoec-006-optical-amplification-engineering-edfa-raman-gain-noise-figure-osnr-span-planning/"
    },
    "optical signal-to-noise ratio (OSNR)": {
        "category": "Fiber optics — Optical amplification",
        "source_title": "OSFOEC.006: Optical Amplification Engineering — EDFA, Raman, Gain, Noise Figure, OSNR, and Span Planning",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfoec-006-optical-amplification-engineering-edfa-raman-gain-noise-figure-osnr-span-planning/"
    },
    "optical span": {
        "category": "Fiber optics — Optical amplification",
        "source_title": "OSFOEC.006: Optical Amplification Engineering — EDFA, Raman, Gain, Noise Figure, OSNR, and Span Planning",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfoec-006-optical-amplification-engineering-edfa-raman-gain-noise-figure-osnr-span-planning/"
    },
    "optical amplifier saturation": {
        "category": "Fiber optics — Optical amplification",
        "source_title": "OSFOEC.006: Optical Amplification Engineering — EDFA, Raman, Gain, Noise Figure, OSNR, and Span Planning",
        "source_url": "https://bitcoinversus.tech/2026/10/08/osfoec-006-optical-amplification-engineering-edfa-raman-gain-noise-figure-osnr-span-planning/"
    },
    "coherent optical transmission": {
        "category": "Fiber optics — Coherent transmission",
        "source_title": "OSFOEC.007: Coherent Optical Transmission Engineering — I/Q Modulation, QPSK/QAM, Coherent Receivers, DSP, OSNR, FEC, and Reach",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-coherent-optical-transmission-engineering-i-q-modulation-qpsk-qam-coherent-receivers-dsp-osnr-fec-and-reach/"
    },
    "in-phase and quadrature modulation (I/Q)": {
        "category": "Fiber optics — Coherent transmission",
        "source_title": "OSFOEC.007: Coherent Optical Transmission Engineering — I/Q Modulation, QPSK/QAM, Coherent Receivers, DSP, OSNR, FEC, and Reach",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-coherent-optical-transmission-engineering-i-q-modulation-qpsk-qam-coherent-receivers-dsp-osnr-fec-and-reach/"
    },
    "quadrature phase shift keying (QPSK)": {
        "category": "Fiber optics — Coherent transmission",
        "source_title": "OSFOEC.007: Coherent Optical Transmission Engineering — I/Q Modulation, QPSK/QAM, Coherent Receivers, DSP, OSNR, FEC, and Reach",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-coherent-optical-transmission-engineering-i-q-modulation-qpsk-qam-coherent-receivers-dsp-osnr-fec-and-reach/"
    },
    "quadrature amplitude modulation (QAM)": {
        "category": "Fiber optics — Coherent transmission",
        "source_title": "OSFOEC.007: Coherent Optical Transmission Engineering — I/Q Modulation, QPSK/QAM, Coherent Receivers, DSP, OSNR, FEC, and Reach",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-coherent-optical-transmission-engineering-i-q-modulation-qpsk-qam-coherent-receivers-dsp-osnr-fec-and-reach/"
    },
    "coherent receiver": {
        "category": "Fiber optics — Coherent transmission",
        "source_title": "OSFOEC.007: Coherent Optical Transmission Engineering — I/Q Modulation, QPSK/QAM, Coherent Receivers, DSP, OSNR, FEC, and Reach",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-coherent-optical-transmission-engineering-i-q-modulation-qpsk-qam-coherent-receivers-dsp-osnr-fec-and-reach/"
    },
    "local oscillator laser": {
        "category": "Fiber optics — Coherent transmission",
        "source_title": "OSFOEC.007: Coherent Optical Transmission Engineering — I/Q Modulation, QPSK/QAM, Coherent Receivers, DSP, OSNR, FEC, and Reach",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-coherent-optical-transmission-engineering-i-q-modulation-qpsk-qam-coherent-receivers-dsp-osnr-fec-and-reach/"
    },
    "optical digital signal processing (DSP)": {
        "category": "Fiber optics — Coherent transmission",
        "source_title": "OSFOEC.007: Coherent Optical Transmission Engineering — I/Q Modulation, QPSK/QAM, Coherent Receivers, DSP, OSNR, FEC, and Reach",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-coherent-optical-transmission-engineering-i-q-modulation-qpsk-qam-coherent-receivers-dsp-osnr-fec-and-reach/"
    },
    "dual-polarization modulation": {
        "category": "Fiber optics — Coherent transmission",
        "source_title": "OSFOEC.007: Coherent Optical Transmission Engineering — I/Q Modulation, QPSK/QAM, Coherent Receivers, DSP, OSNR, FEC, and Reach",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-coherent-optical-transmission-engineering-i-q-modulation-qpsk-qam-coherent-receivers-dsp-osnr-fec-and-reach/"
    },
    "optical constellation diagram": {
        "category": "Fiber optics — Coherent transmission",
        "source_title": "OSFOEC.007: Coherent Optical Transmission Engineering — I/Q Modulation, QPSK/QAM, Coherent Receivers, DSP, OSNR, FEC, and Reach",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-coherent-optical-transmission-engineering-i-q-modulation-qpsk-qam-coherent-receivers-dsp-osnr-fec-and-reach/"
    },
    "optical Kerr effect": {
        "category": "Fiber optics — Nonlinear effects",
        "source_title": "OSFOEC.007: Fiber Nonlinearities Engineering — Kerr Effect, SPM, XPM, FWM, SBS, SRS, and Launch-Power Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-fiber-nonlinearities-kerr-spm-xpm-fwm-sbs-srs-launch-power/"
    },
    "self-phase modulation (SPM)": {
        "category": "Fiber optics — Nonlinear effects",
        "source_title": "OSFOEC.007: Fiber Nonlinearities Engineering — Kerr Effect, SPM, XPM, FWM, SBS, SRS, and Launch-Power Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-fiber-nonlinearities-kerr-spm-xpm-fwm-sbs-srs-launch-power/"
    },
    "cross-phase modulation (XPM)": {
        "category": "Fiber optics — Nonlinear effects",
        "source_title": "OSFOEC.007: Fiber Nonlinearities Engineering — Kerr Effect, SPM, XPM, FWM, SBS, SRS, and Launch-Power Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-fiber-nonlinearities-kerr-spm-xpm-fwm-sbs-srs-launch-power/"
    },
    "four-wave mixing (FWM)": {
        "category": "Fiber optics — Nonlinear effects",
        "source_title": "OSFOEC.007: Fiber Nonlinearities Engineering — Kerr Effect, SPM, XPM, FWM, SBS, SRS, and Launch-Power Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-fiber-nonlinearities-kerr-spm-xpm-fwm-sbs-srs-launch-power/"
    },
    "stimulated Brillouin scattering (SBS)": {
        "category": "Fiber optics — Nonlinear effects",
        "source_title": "OSFOEC.007: Fiber Nonlinearities Engineering — Kerr Effect, SPM, XPM, FWM, SBS, SRS, and Launch-Power Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-fiber-nonlinearities-kerr-spm-xpm-fwm-sbs-srs-launch-power/"
    },
    "stimulated Raman scattering (SRS)": {
        "category": "Fiber optics — Nonlinear effects",
        "source_title": "OSFOEC.007: Fiber Nonlinearities Engineering — Kerr Effect, SPM, XPM, FWM, SBS, SRS, and Launch-Power Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-fiber-nonlinearities-kerr-spm-xpm-fwm-sbs-srs-launch-power/"
    },
    "optical launch-power optimization": {
        "category": "Fiber optics — Nonlinear effects",
        "source_title": "OSFOEC.007: Fiber Nonlinearities Engineering — Kerr Effect, SPM, XPM, FWM, SBS, SRS, and Launch-Power Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/09/osfoec-007-fiber-nonlinearities-kerr-spm-xpm-fwm-sbs-srs-launch-power/"
    },
    "reconfigurable optical add-drop multiplexer (ROADM)": {
        "category": "Fiber optics — Optical line systems",
        "source_title": "OSFOEC.008: ROADM and Optical Line Systems",
        "source_url": "https://bitcoinversus.tech/2026/10/11/osfoec-008-roadm-optical-line-systems/"
    },
    "wavelength selective switch (WSS)": {
        "category": "Fiber optics — Optical line systems",
        "source_title": "OSFOEC.008: ROADM and Optical Line Systems",
        "source_url": "https://bitcoinversus.tech/2026/10/11/osfoec-008-roadm-optical-line-systems/"
    },
    "optical add-drop multiplexer (OADM)": {
        "category": "Fiber optics — Optical line systems",
        "source_title": "OSFOEC.008: ROADM and Optical Line Systems",
        "source_url": "https://bitcoinversus.tech/2026/10/11/osfoec-008-roadm-optical-line-systems/"
    },
    "colorless ROADM": {
        "category": "Fiber optics — Optical line systems",
        "source_title": "OSFOEC.008: ROADM and Optical Line Systems",
        "source_url": "https://bitcoinversus.tech/2026/10/11/osfoec-008-roadm-optical-line-systems/"
    },
    "directionless ROADM": {
        "category": "Fiber optics — Optical line systems",
        "source_title": "OSFOEC.008: ROADM and Optical Line Systems",
        "source_url": "https://bitcoinversus.tech/2026/10/11/osfoec-008-roadm-optical-line-systems/"
    },
    "contentionless ROADM": {
        "category": "Fiber optics — Optical line systems",
        "source_title": "OSFOEC.008: ROADM and Optical Line Systems",
        "source_url": "https://bitcoinversus.tech/2026/10/11/osfoec-008-roadm-optical-line-systems/"
    },
    "optical line system": {
        "category": "Fiber optics — Optical line systems",
        "source_title": "OSFOEC.008: ROADM and Optical Line Systems",
        "source_url": "https://bitcoinversus.tech/2026/10/11/osfoec-008-roadm-optical-line-systems/"
    },
    "optical network protection": {
        "category": "Fiber optics — Protection and restoration",
        "source_title": "OSFOEC.009: Optical Network Protection and Restoration",
        "source_url": "https://bitcoinversus.tech/2026/10/12/osfoec-009-optical-network-protection-restoration/"
    },
    "optical network restoration": {
        "category": "Fiber optics — Protection and restoration",
        "source_title": "OSFOEC.009: Optical Network Protection and Restoration",
        "source_url": "https://bitcoinversus.tech/2026/10/12/osfoec-009-optical-network-protection-restoration/"
    },
    "1+1 optical protection": {
        "category": "Fiber optics — Protection and restoration",
        "source_title": "OSFOEC.009: Optical Network Protection and Restoration",
        "source_url": "https://bitcoinversus.tech/2026/10/12/osfoec-009-optical-network-protection-restoration/"
    },
    "shared-risk link group (SRLG)": {
        "category": "Fiber optics — Protection and restoration",
        "source_title": "OSFOEC.009: Optical Network Protection and Restoration",
        "source_url": "https://bitcoinversus.tech/2026/10/12/osfoec-009-optical-network-protection-restoration/"
    },
    "fiber route diversity": {
        "category": "Fiber optics — Protection and restoration",
        "source_title": "OSFOEC.009: Optical Network Protection and Restoration",
        "source_url": "https://bitcoinversus.tech/2026/10/12/osfoec-009-optical-network-protection-restoration/"
    },
    "optical performance monitoring (OPM)": {
        "category": "Fiber optics — Optical telemetry",
        "source_title": "OSFOEC.010: Optical Performance Monitoring and Telemetry",
        "source_url": "https://bitcoinversus.tech/2026/10/13/osfoec-010-optical-performance-monitoring-telemetry/"
    },
    "optical telemetry": {
        "category": "Fiber optics — Optical telemetry",
        "source_title": "OSFOEC.010: Optical Performance Monitoring and Telemetry",
        "source_url": "https://bitcoinversus.tech/2026/10/13/osfoec-010-optical-performance-monitoring-telemetry/"
    },
    "laser bias current": {
        "category": "Fiber optics — Optical telemetry",
        "source_title": "OSFOEC.010: Optical Performance Monitoring and Telemetry",
        "source_url": "https://bitcoinversus.tech/2026/10/13/osfoec-010-optical-performance-monitoring-telemetry/"
    },
    "optical power alarm": {
        "category": "Fiber optics — Optical telemetry",
        "source_title": "OSFOEC.010: Optical Performance Monitoring and Telemetry",
        "source_url": "https://bitcoinversus.tech/2026/10/13/osfoec-010-optical-performance-monitoring-telemetry/"
    },
    "optical performance baseline": {
        "category": "Fiber optics — Optical telemetry",
        "source_title": "OSFOEC.010: Optical Performance Monitoring and Telemetry",
        "source_url": "https://bitcoinversus.tech/2026/10/13/osfoec-010-optical-performance-monitoring-telemetry/"
    },
    "optical transport network (OTN)": {
        "category": "Fiber optics — Optical transport",
        "source_title": "OSFOEC.011: Optical Transport Network Engineering",
        "source_url": "https://bitcoinversus.tech/2026/10/14/osfoec-011-optical-transport-network-engineering/"
    },
    "optical channel data unit (ODU)": {
        "category": "Fiber optics — Optical transport",
        "source_title": "OSFOEC.011: Optical Transport Network Engineering",
        "source_url": "https://bitcoinversus.tech/2026/10/14/osfoec-011-optical-transport-network-engineering/"
    },
    "optical channel transport unit (OTU)": {
        "category": "Fiber optics — Optical transport",
        "source_title": "OSFOEC.011: Optical Transport Network Engineering",
        "source_url": "https://bitcoinversus.tech/2026/10/14/osfoec-011-optical-transport-network-engineering/"
    },
    "OTN client mapping": {
        "category": "Fiber optics — Optical transport",
        "source_title": "OSFOEC.011: Optical Transport Network Engineering",
        "source_url": "https://bitcoinversus.tech/2026/10/14/osfoec-011-optical-transport-network-engineering/"
    },
    "optical channel (OCh)": {
        "category": "Fiber optics — Optical transport",
        "source_title": "OSFOEC.011: Optical Transport Network Engineering",
        "source_url": "https://bitcoinversus.tech/2026/10/14/osfoec-011-optical-transport-network-engineering/"
    },
    "optical reflectance": {
        "category": "Fiber optics — Reflection",
        "source_title": "OSFOEC.012: Optical Reflectance and Return Loss Engineering",
        "source_url": "https://bitcoinversus.tech/2026/10/27/osfoec-012-optical-reflectance-return-loss-engineering/"
    },
    "discrete-event reflectance": {
        "category": "Fiber optics — Reflection",
        "source_title": "OSFOEC.012: Optical Reflectance and Return Loss Engineering",
        "source_url": "https://bitcoinversus.tech/2026/10/27/osfoec-012-optical-reflectance-return-loss-engineering/"
    },
    "aggregate optical return loss": {
        "category": "Fiber optics — Reflection",
        "source_title": "OSFOEC.012: Optical Reflectance and Return Loss Engineering",
        "source_url": "https://bitcoinversus.tech/2026/10/27/osfoec-012-optical-reflectance-return-loss-engineering/"
    },
    "index-matching material": {
        "category": "Fiber optics — Reflection",
        "source_title": "OSFOEC.012: Optical Reflectance and Return Loss Engineering",
        "source_url": "https://bitcoinversus.tech/2026/10/27/osfoec-012-optical-reflectance-return-loss-engineering/"
    },
    "OTDR gainer": {
        "category": "Fiber optics — Bidirectional OTDR",
        "source_title": "OSFOEC.013: Bidirectional OTDR Engineering — Gainers, Event Loss and Trace Validation",
        "source_url": "https://bitcoinversus.tech/2026/10/29/osfoec-013-bidirectional-otdr-engineering-gainers-event-loss-trace-validation/"
    },
    "bidirectional OTDR averaging": {
        "category": "Fiber optics — Bidirectional OTDR",
        "source_title": "OSFOEC.013: Bidirectional OTDR Engineering — Gainers, Event Loss and Trace Validation",
        "source_url": "https://bitcoinversus.tech/2026/10/29/osfoec-013-bidirectional-otdr-engineering-gainers-event-loss-trace-validation/"
    },
    "backscatter coefficient mismatch": {
        "category": "Fiber optics — Bidirectional OTDR",
        "source_title": "OSFOEC.013: Bidirectional OTDR Engineering — Gainers, Event Loss and Trace Validation",
        "source_url": "https://bitcoinversus.tech/2026/10/29/osfoec-013-bidirectional-otdr-engineering-gainers-event-loss-trace-validation/"
    },
    "OTDR trace alignment": {
        "category": "Fiber optics — Bidirectional OTDR",
        "source_title": "OSFOEC.013: Bidirectional OTDR Engineering — Gainers, Event Loss and Trace Validation",
        "source_url": "https://bitcoinversus.tech/2026/10/29/osfoec-013-bidirectional-otdr-engineering-gainers-event-loss-trace-validation/"
    },
    "distributed temperature sensing (DTS)": {
        "category": "Fiber optics — Distributed temperature sensing",
        "source_title": "OSFOEC.014: Distributed Fiber-Optic Temperature Sensing — Raman Backscatter, Calibration, and Hotspot Localization",
        "source_url": "https://bitcoinversus.tech/2026/11/07/osfoec-014-distributed-fiber-optic-temperature-sensing-raman-calibration/"
    },
    "Raman backscatter": {
        "category": "Fiber optics — Distributed temperature sensing",
        "source_title": "OSFOEC.014: Distributed Fiber-Optic Temperature Sensing — Raman Backscatter, Calibration, and Hotspot Localization",
        "source_url": "https://bitcoinversus.tech/2026/11/07/osfoec-014-distributed-fiber-optic-temperature-sensing-raman-calibration/"
    },
    "Stokes scattering": {
        "category": "Fiber optics — Distributed temperature sensing",
        "source_title": "OSFOEC.014: Distributed Fiber-Optic Temperature Sensing — Raman Backscatter, Calibration, and Hotspot Localization",
        "source_url": "https://bitcoinversus.tech/2026/11/07/osfoec-014-distributed-fiber-optic-temperature-sensing-raman-calibration/"
    },
    "anti-Stokes scattering": {
        "category": "Fiber optics — Distributed temperature sensing",
        "source_title": "OSFOEC.014: Distributed Fiber-Optic Temperature Sensing — Raman Backscatter, Calibration, and Hotspot Localization",
        "source_url": "https://bitcoinversus.tech/2026/11/07/osfoec-014-distributed-fiber-optic-temperature-sensing-raman-calibration/"
    },
    "DTS calibration": {
        "category": "Fiber optics — Distributed temperature sensing",
        "source_title": "OSFOEC.014: Distributed Fiber-Optic Temperature Sensing — Raman Backscatter, Calibration, and Hotspot Localization",
        "source_url": "https://bitcoinversus.tech/2026/11/07/osfoec-014-distributed-fiber-optic-temperature-sensing-raman-calibration/"
    },
    "hotspot localization": {
        "category": "Fiber optics — Distributed temperature sensing",
        "source_title": "OSFOEC.014: Distributed Fiber-Optic Temperature Sensing — Raman Backscatter, Calibration, and Hotspot Localization",
        "source_url": "https://bitcoinversus.tech/2026/11/07/osfoec-014-distributed-fiber-optic-temperature-sensing-raman-calibration/"
    },
    "Brillouin distributed sensing": {
        "category": "Fiber optics — Brillouin sensing",
        "source_title": "OSFOEC.015 — Brillouin Distributed Strain Sensing: BOTDA, BOTDR and Temperature Compensation",
        "source_url": "https://bitcoinversus.tech/2026/11/17/osfoec-015-brillouin-distributed-strain-sensing-botda-botdr-temperature-compensation/"
    },
    "Brillouin frequency shift": {
        "category": "Fiber optics — Brillouin sensing",
        "source_title": "OSFOEC.015 — Brillouin Distributed Strain Sensing: BOTDA, BOTDR and Temperature Compensation",
        "source_url": "https://bitcoinversus.tech/2026/11/17/osfoec-015-brillouin-distributed-strain-sensing-botda-botdr-temperature-compensation/"
    },
    "Brillouin optical time-domain analysis (BOTDA)": {
        "category": "Fiber optics — Brillouin sensing",
        "source_title": "OSFOEC.015 — Brillouin Distributed Strain Sensing: BOTDA, BOTDR and Temperature Compensation",
        "source_url": "https://bitcoinversus.tech/2026/11/17/osfoec-015-brillouin-distributed-strain-sensing-botda-botdr-temperature-compensation/"
    },
    "Brillouin optical time-domain reflectometry (BOTDR)": {
        "category": "Fiber optics — Brillouin sensing",
        "source_title": "OSFOEC.015 — Brillouin Distributed Strain Sensing: BOTDA, BOTDR and Temperature Compensation",
        "source_url": "https://bitcoinversus.tech/2026/11/17/osfoec-015-brillouin-distributed-strain-sensing-botda-botdr-temperature-compensation/"
    },
    "strain-temperature cross-sensitivity": {
        "category": "Fiber optics — Brillouin sensing",
        "source_title": "OSFOEC.015 — Brillouin Distributed Strain Sensing: BOTDA, BOTDR and Temperature Compensation",
        "source_url": "https://bitcoinversus.tech/2026/11/17/osfoec-015-brillouin-distributed-strain-sensing-botda-botdr-temperature-compensation/"
    },
    "fiber Bragg grating (FBG)": {
        "category": "Fiber optics — Bragg grating sensors",
        "source_title": "OSFOEC.016: How Fiber Bragg Grating Sensors Measure Strain and Temperature",
        "source_url": "https://bitcoinversus.tech/2026/11/21/osfoec-016-fiber-bragg-grating-sensors-strain-temperature-interrogators/"
    },
    "Bragg wavelength": {
        "category": "Fiber optics — Bragg grating sensors",
        "source_title": "OSFOEC.016: How Fiber Bragg Grating Sensors Measure Strain and Temperature",
        "source_url": "https://bitcoinversus.tech/2026/11/21/osfoec-016-fiber-bragg-grating-sensors-strain-temperature-interrogators/"
    },
    "grating period": {
        "category": "Fiber optics — Bragg grating sensors",
        "source_title": "OSFOEC.016: How Fiber Bragg Grating Sensors Measure Strain and Temperature",
        "source_url": "https://bitcoinversus.tech/2026/11/21/osfoec-016-fiber-bragg-grating-sensors-strain-temperature-interrogators/"
    },
    "fiber strain sensor": {
        "category": "Fiber optics — Bragg grating sensors",
        "source_title": "OSFOEC.016: How Fiber Bragg Grating Sensors Measure Strain and Temperature",
        "source_url": "https://bitcoinversus.tech/2026/11/21/osfoec-016-fiber-bragg-grating-sensors-strain-temperature-interrogators/"
    },
    "optical interrogator": {
        "category": "Fiber optics — Bragg grating sensors",
        "source_title": "OSFOEC.016: How Fiber Bragg Grating Sensors Measure Strain and Temperature",
        "source_url": "https://bitcoinversus.tech/2026/11/21/osfoec-016-fiber-bragg-grating-sensors-strain-temperature-interrogators/"
    },
    "distributed acoustic sensing (DAS)": {
        "category": "Fiber optics — Distributed acoustic sensing",
        "source_title": "OSFOEC.017: How Fiber-Optic Cables Detect Vibration With DAS",
        "source_url": "https://bitcoinversus.tech/2026/11/22/osfoec-017-distributed-acoustic-sensing-rayleigh-fiber-vibration/"
    },
    "sensing gauge length": {
        "category": "Fiber optics — Distributed acoustic sensing",
        "source_title": "OSFOEC.017: How Fiber-Optic Cables Detect Vibration With DAS",
        "source_url": "https://bitcoinversus.tech/2026/11/22/osfoec-017-distributed-acoustic-sensing-rayleigh-fiber-vibration/"
    },
    "strain rate": {
        "category": "Fiber optics — Distributed acoustic sensing",
        "source_title": "OSFOEC.017: How Fiber-Optic Cables Detect Vibration With DAS",
        "source_url": "https://bitcoinversus.tech/2026/11/22/osfoec-017-distributed-acoustic-sensing-rayleigh-fiber-vibration/"
    },
    "phase-sensitive OTDR": {
        "category": "Fiber optics — Distributed acoustic sensing",
        "source_title": "OSFOEC.017: How Fiber-Optic Cables Detect Vibration With DAS",
        "source_url": "https://bitcoinversus.tech/2026/11/22/osfoec-017-distributed-acoustic-sensing-rayleigh-fiber-vibration/"
    },
    "optical frequency-domain reflectometry (OFDR)": {
        "category": "Fiber optics — Frequency-domain reflectometry",
        "source_title": "OSFOEC.018: How Swept Lasers Locate Fiber Faults With OFDR",
        "source_url": "https://bitcoinversus.tech/2026/11/23/osfoec-018-optical-frequency-domain-reflectometry-swept-laser-spatial-resolution/"
    },
    "swept laser": {
        "category": "Fiber optics — Frequency-domain reflectometry",
        "source_title": "OSFOEC.018: How Swept Lasers Locate Fiber Faults With OFDR",
        "source_url": "https://bitcoinversus.tech/2026/11/23/osfoec-018-optical-frequency-domain-reflectometry-swept-laser-spatial-resolution/"
    },
    "optical interferometer": {
        "category": "Fiber optics — Frequency-domain reflectometry",
        "source_title": "OSFOEC.018: How Swept Lasers Locate Fiber Faults With OFDR",
        "source_url": "https://bitcoinversus.tech/2026/11/23/osfoec-018-optical-frequency-domain-reflectometry-swept-laser-spatial-resolution/"
    },
    "OFDR spatial resolution": {
        "category": "Fiber optics — Frequency-domain reflectometry",
        "source_title": "OSFOEC.018: How Swept Lasers Locate Fiber Faults With OFDR",
        "source_url": "https://bitcoinversus.tech/2026/11/23/osfoec-018-optical-frequency-domain-reflectometry-swept-laser-spatial-resolution/"
    },
    "optical sampling interval": {
        "category": "Fiber optics — Frequency-domain reflectometry",
        "source_title": "OSFOEC.018: How Swept Lasers Locate Fiber Faults With OFDR",
        "source_url": "https://bitcoinversus.tech/2026/11/23/osfoec-018-optical-frequency-domain-reflectometry-swept-laser-spatial-resolution/"
    },
    "polarization-maintaining fiber (PM fiber)": {
        "category": "Fiber optics — Polarization",
        "source_title": "OSFOEC.019: Polarization-Maintaining Fiber — Birefringence, Beat Length and Extinction Ratio",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfoec-019-polarization-maintaining-fiber-birefringence-beat-length-per/"
    },
    "birefringence": {
        "category": "Fiber optics — Polarization",
        "source_title": "OSFOEC.019: Polarization-Maintaining Fiber — Birefringence, Beat Length and Extinction Ratio",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfoec-019-polarization-maintaining-fiber-birefringence-beat-length-per/"
    },
    "principal polarization axes": {
        "category": "Fiber optics — Polarization",
        "source_title": "OSFOEC.019: Polarization-Maintaining Fiber — Birefringence, Beat Length and Extinction Ratio",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfoec-019-polarization-maintaining-fiber-birefringence-beat-length-per/"
    },
    "polarization beat length": {
        "category": "Fiber optics — Polarization",
        "source_title": "OSFOEC.019: Polarization-Maintaining Fiber — Birefringence, Beat Length and Extinction Ratio",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfoec-019-polarization-maintaining-fiber-birefringence-beat-length-per/"
    },
    "polarization extinction ratio (PER)": {
        "category": "Fiber optics — Polarization",
        "source_title": "OSFOEC.019: Polarization-Maintaining Fiber — Birefringence, Beat Length and Extinction Ratio",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfoec-019-polarization-maintaining-fiber-birefringence-beat-length-per/"
    },
    "polarization-dependent loss (PDL)": {
        "category": "Fiber optics — Polarization",
        "source_title": "OSFOEC.019: Polarization-Maintaining Fiber — Birefringence, Beat Length and Extinction Ratio",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfoec-019-polarization-maintaining-fiber-birefringence-beat-length-per/"
    },
    "PANDA fiber": {
        "category": "Fiber optics — Polarization",
        "source_title": "OSFOEC.019: Polarization-Maintaining Fiber — Birefringence, Beat Length and Extinction Ratio",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfoec-019-polarization-maintaining-fiber-birefringence-beat-length-per/"
    },
    "fast axis": {
        "category": "Fiber optics — Polarization",
        "source_title": "OSFOEC.019: Polarization-Maintaining Fiber — Birefringence, Beat Length and Extinction Ratio",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfoec-019-polarization-maintaining-fiber-birefringence-beat-length-per/"
    },
    "slow axis": {
        "category": "Fiber optics — Polarization",
        "source_title": "OSFOEC.019: Polarization-Maintaining Fiber — Birefringence, Beat Length and Extinction Ratio",
        "source_url": "https://bitcoinversus.tech/2026/11/28/osfoec-019-polarization-maintaining-fiber-birefringence-beat-length-per/"
    },
    "bend-insensitive single-mode fiber": {
        "category": "Fiber optics — Bend-insensitive fiber",
        "source_title": "OSFOEC.020: Bend-Insensitive Single-Mode Fiber Engineering — G.657 Classes, Macrobend Limits and Link Design",
        "source_url": "https://bitcoinversus.tech/2026/12/02/osfoec-020-bend-insensitive-single-mode-fiber-engineering-g657-macrobend-limits-link-design/"
    },
    "ITU-T G.657": {
        "category": "Fiber optics — Bend-insensitive fiber",
        "source_title": "OSFOEC.020: Bend-Insensitive Single-Mode Fiber Engineering — G.657 Classes, Macrobend Limits and Link Design",
        "source_url": "https://bitcoinversus.tech/2026/12/02/osfoec-020-bend-insensitive-single-mode-fiber-engineering-g657-macrobend-limits-link-design/"
    },
    "ITU-T G.652": {
        "category": "Fiber optics — Bend-insensitive fiber",
        "source_title": "OSFOEC.020: Bend-Insensitive Single-Mode Fiber Engineering — G.657 Classes, Macrobend Limits and Link Design",
        "source_url": "https://bitcoinversus.tech/2026/12/02/osfoec-020-bend-insensitive-single-mode-fiber-engineering-g657-macrobend-limits-link-design/"
    },
    "trench-assisted fiber": {
        "category": "Fiber optics — Bend-insensitive fiber",
        "source_title": "OSFOEC.020: Bend-Insensitive Single-Mode Fiber Engineering — G.657 Classes, Macrobend Limits and Link Design",
        "source_url": "https://bitcoinversus.tech/2026/12/02/osfoec-020-bend-insensitive-single-mode-fiber-engineering-g657-macrobend-limits-link-design/"
    },
    "digital optical monitoring (DOM)": {
        "category": "Fiber optics — 800G optical diagnostics",
        "source_title": "OSNTC.044: Troubleshooting 800G Optics With DOM and FEC",
        "source_url": "https://bitcoinversus.tech/2026/11/19/osntc-044-800g-optical-dom-rx-power-fec-troubleshooting/"
    },
    "optical lane": {
        "category": "Fiber optics — 800G optical diagnostics",
        "source_title": "OSNTC.044: Troubleshooting 800G Optics With DOM and FEC",
        "source_url": "https://bitcoinversus.tech/2026/11/19/osntc-044-800g-optical-dom-rx-power-fec-troubleshooting/"
    },
    "host electrical lane": {
        "category": "Fiber optics — 800G optical diagnostics",
        "source_title": "OSNTC.044: Troubleshooting 800G Optics With DOM and FEC",
        "source_url": "https://bitcoinversus.tech/2026/11/19/osntc-044-800g-optical-dom-rx-power-fec-troubleshooting/"
    },
    "optical lane alarm": {
        "category": "Fiber optics — 800G optical diagnostics",
        "source_title": "OSNTC.044: Troubleshooting 800G Optics With DOM and FEC",
        "source_url": "https://bitcoinversus.tech/2026/11/19/osntc-044-800g-optical-dom-rx-power-fec-troubleshooting/"
    },
    "module temperature telemetry": {
        "category": "Fiber optics — 800G optical diagnostics",
        "source_title": "OSNTC.044: Troubleshooting 800G Optics With DOM and FEC",
        "source_url": "https://bitcoinversus.tech/2026/11/19/osntc-044-800g-optical-dom-rx-power-fec-troubleshooting/"
    },
    "800G breakout": {
        "category": "Fiber optics — Breakout",
        "source_title": "OSNTC.043 — 800G Breakout Port Mapping and 2×400G / 8×100G Verification",
        "source_url": "https://bitcoinversus.tech/2026/11/15/osntc-043-800g-breakout-port-channelization-2x400g-8x100g-verification/"
    },
    "optical lane mapping": {
        "category": "Fiber optics — Breakout",
        "source_title": "OSNTC.043 — 800G Breakout Port Mapping and 2×400G / 8×100G Verification",
        "source_url": "https://bitcoinversus.tech/2026/11/15/osntc-043-800g-breakout-port-channelization-2x400g-8x100g-verification/"
    },
    "port channelization": {
        "category": "Fiber optics — Breakout",
        "source_title": "OSNTC.043 — 800G Breakout Port Mapping and 2×400G / 8×100G Verification",
        "source_url": "https://bitcoinversus.tech/2026/11/15/osntc-043-800g-breakout-port-channelization-2x400g-8x100g-verification/"
    },
    "optical transceiver cage": {
        "category": "Fiber optics — 800G module formats",
        "source_title": "OSNTC.042 — OSFP vs QSFP-DD 800G Optics, Host Cages and Compatibility",
        "source_url": "https://bitcoinversus.tech/2026/11/14/osntc-042-osfp-vs-qsfp-dd-800g-host-cages-lanes-compatibility/"
    },
    "common management interface specification (CMIS)": {
        "category": "Fiber optics — 800G module formats",
        "source_title": "OSNTC.042 — OSFP vs QSFP-DD 800G Optics, Host Cages and Compatibility",
        "source_url": "https://bitcoinversus.tech/2026/11/14/osntc-042-osfp-vs-qsfp-dd-800g-host-cages-lanes-compatibility/"
    },
    "module power class": {
        "category": "Fiber optics — 800G module formats",
        "source_title": "OSNTC.042 — OSFP vs QSFP-DD 800G Optics, Host Cages and Compatibility",
        "source_url": "https://bitcoinversus.tech/2026/11/14/osntc-042-osfp-vs-qsfp-dd-800g-host-cages-lanes-compatibility/"
    },
    "optical waveguide": {
        "category": "Fiber optics — Additional fiber foundations",
        "source_title": "Related lesson: OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "core diameter": {
        "category": "Fiber optics — Additional fiber foundations",
        "source_title": "Related lesson: OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "cladding diameter": {
        "category": "Fiber optics — Additional fiber foundations",
        "source_title": "Related lesson: OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "fiber optic patch cord": {
        "category": "Fiber optics — Additional fiber foundations",
        "source_title": "Related lesson: OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "tight-buffered fiber": {
        "category": "Fiber optics — Additional fiber foundations",
        "source_title": "Related lesson: OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "loose-tube fiber": {
        "category": "Fiber optics — Additional fiber foundations",
        "source_title": "Related lesson: OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "armored fiber cable": {
        "category": "Fiber optics — Additional fiber foundations",
        "source_title": "Related lesson: OSFOTC.001: Fiber Optic Safety, Handling, Inspection, and Cleaning Basics",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfotc-001-fiber-optic-safety-handling-inspection-cleaning-basics/"
    },
    "OS1 fiber": {
        "category": "Fiber optics — Additional fiber types",
        "source_title": "Related lesson: OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "OS2 fiber": {
        "category": "Fiber optics — Additional fiber types",
        "source_title": "Related lesson: OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "OM1 fiber": {
        "category": "Fiber optics — Additional fiber types",
        "source_title": "Related lesson: OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "OM2 fiber": {
        "category": "Fiber optics — Additional fiber types",
        "source_title": "Related lesson: OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "OM3 fiber": {
        "category": "Fiber optics — Additional fiber types",
        "source_title": "Related lesson: OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "OM4 fiber": {
        "category": "Fiber optics — Additional fiber types",
        "source_title": "Related lesson: OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "OM5 fiber": {
        "category": "Fiber optics — Additional fiber types",
        "source_title": "Related lesson: OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "effective modal bandwidth (EMB)": {
        "category": "Fiber optics — Additional fiber types",
        "source_title": "Related lesson: OSFOEC.002: Fiber Dispersion Engineering — Modal, Chromatic, PMD, Pulse Broadening, and Reach Limits",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-002-fiber-dispersion-engineering-modal-chromatic-pmd-pulse-broadening-reach-limits/"
    },
    "vertical-cavity surface-emitting laser (VCSEL)": {
        "category": "Fiber optics — Additional module technology",
        "source_title": "Related lesson: OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "distributed feedback laser (DFB laser)": {
        "category": "Fiber optics — Additional module technology",
        "source_title": "Related lesson: OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "electro-absorption modulated laser (EML)": {
        "category": "Fiber optics — Additional module technology",
        "source_title": "Related lesson: OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "PIN photodiode": {
        "category": "Fiber optics — Additional module technology",
        "source_title": "Related lesson: OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "avalanche photodiode (APD)": {
        "category": "Fiber optics — Additional module technology",
        "source_title": "Related lesson: OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "optical engine": {
        "category": "Fiber optics — Additional module technology",
        "source_title": "Related lesson: OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "active optical cable (AOC)": {
        "category": "Fiber optics — Additional module technology",
        "source_title": "Related lesson: OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "direct attach copper (DAC)": {
        "category": "Fiber optics — Additional module technology",
        "source_title": "Related lesson: OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "linear pluggable optics (LPO)": {
        "category": "Fiber optics — Additional module technology",
        "source_title": "Related lesson: OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "co-packaged optics (CPO)": {
        "category": "Fiber optics — Additional module technology",
        "source_title": "Related lesson: OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    },
    "optical modulation amplitude (OMA)": {
        "category": "Fiber optics — Additional high-speed metrics",
        "source_title": "Related lesson: OSFOEC.004: High-Speed Optical Signaling — NRZ, PAM4, Symbol Rate, Eye Diagrams, BER, and FEC",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfoec-004-high-speed-optical-signaling-nrz-pam4-symbol-rate-eye-diagrams-ber-fec/"
    },
    "extinction ratio": {
        "category": "Fiber optics — Additional high-speed metrics",
        "source_title": "Related lesson: OSFOEC.004: High-Speed Optical Signaling — NRZ, PAM4, Symbol Rate, Eye Diagrams, BER, and FEC",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfoec-004-high-speed-optical-signaling-nrz-pam4-symbol-rate-eye-diagrams-ber-fec/"
    },
    "transmitter and dispersion eye closure quaternary (TDECQ)": {
        "category": "Fiber optics — Additional high-speed metrics",
        "source_title": "Related lesson: OSFOEC.004: High-Speed Optical Signaling — NRZ, PAM4, Symbol Rate, Eye Diagrams, BER, and FEC",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfoec-004-high-speed-optical-signaling-nrz-pam4-symbol-rate-eye-diagrams-ber-fec/"
    },
    "bit rate": {
        "category": "Fiber optics — Additional high-speed metrics",
        "source_title": "Related lesson: OSFOEC.004: High-Speed Optical Signaling — NRZ, PAM4, Symbol Rate, Eye Diagrams, BER, and FEC",
        "source_url": "https://bitcoinversus.tech/2026/10/06/osfoec-004-high-speed-optical-signaling-nrz-pam4-symbol-rate-eye-diagrams-ber-fec/"
    },
    "short-reach optics (SR)": {
        "category": "Fiber optics — Additional Ethernet optical reaches",
        "source_title": "Related lesson: OSFOEC.001: Optical Link Budget Engineering — dB, Power Budget, Loss Budget, and Design Margin",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-001-optical-link-budget-engineering-db-power-loss-design-margin/"
    },
    "long-reach optics (LR)": {
        "category": "Fiber optics — Additional Ethernet optical reaches",
        "source_title": "Related lesson: OSFOEC.001: Optical Link Budget Engineering — dB, Power Budget, Loss Budget, and Design Margin",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-001-optical-link-budget-engineering-db-power-loss-design-margin/"
    },
    "extended-reach optics (ER)": {
        "category": "Fiber optics — Additional Ethernet optical reaches",
        "source_title": "Related lesson: OSFOEC.001: Optical Link Budget Engineering — dB, Power Budget, Loss Budget, and Design Margin",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-001-optical-link-budget-engineering-db-power-loss-design-margin/"
    },
    "DR optics": {
        "category": "Fiber optics — Additional Ethernet optical reaches",
        "source_title": "Related lesson: OSFOEC.001: Optical Link Budget Engineering — dB, Power Budget, Loss Budget, and Design Margin",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-001-optical-link-budget-engineering-db-power-loss-design-margin/"
    },
    "FR optics": {
        "category": "Fiber optics — Additional Ethernet optical reaches",
        "source_title": "Related lesson: OSFOEC.001: Optical Link Budget Engineering — dB, Power Budget, Loss Budget, and Design Margin",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-001-optical-link-budget-engineering-db-power-loss-design-margin/"
    },
    "optical physical medium dependent (PMD) sublayer": {
        "category": "Fiber optics — Additional Ethernet optical reaches",
        "source_title": "Related lesson: OSFOEC.001: Optical Link Budget Engineering — dB, Power Budget, Loss Budget, and Design Margin",
        "source_url": "https://bitcoinversus.tech/2026/10/04/osfoec-001-optical-link-budget-engineering-db-power-loss-design-margin/"
    },
    "GPON": {
        "category": "Fiber optics — Additional access optics",
        "source_title": "Related lesson: OSFOEC.005: DWDM Channel Planning — ITU-T Frequency Grid, Fixed vs Flexible Slots, Channel Spacing, Mux/Demux, and Guard Bands",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfoec-005-dwdm-channel-planning-itu-frequency-grid-fixed-flexible-slots-channel-spacing-mux-demux-guard-bands/"
    },
    "XGS-PON": {
        "category": "Fiber optics — Additional access optics",
        "source_title": "Related lesson: OSFOEC.005: DWDM Channel Planning — ITU-T Frequency Grid, Fixed vs Flexible Slots, Channel Spacing, Mux/Demux, and Guard Bands",
        "source_url": "https://bitcoinversus.tech/2026/10/07/osfoec-005-dwdm-channel-planning-itu-frequency-grid-fixed-flexible-slots-channel-spacing-mux-demux-guard-bands/"
    },
    "SFP Plus (SFP+)": {
        "category": "Fiber optics — Optic selection",
        "source_title": "OSFOEC.003: Optical Transceiver Selection Engineering — Form Factor, Data Rate, Fiber Type, Wavelength, Reach, and Interoperability",
        "source_url": "https://bitcoinversus.tech/2026/10/05/osfoec-003-optical-transceiver-selection-engineering-form-factor-data-rate-fiber-type-wavelength-reach-interoperability/"
    }
}

_seen_67 = {_term_key(term) for term in BitcoinTerminology}
LEXICON_67_SKIPPED = []
for _term, _definition in LEXICON_67_TERMS.items():
    _key = _term_key(_term)
    if not _key or _key in _seen_67:
        LEXICON_67_SKIPPED.append(_term)
        continue
    BitcoinTerminology[_term] = _definition
    _seen_67.add(_key)
LEXICON_67_ADDED = len(LEXICON_67_TERMS) - len(LEXICON_67_SKIPPED)

# Version 68: photovoltaic engineering, aligned with the UB solar curriculum.
LEXICON_68_TERMS = {
    "solar energy": "Energy received from the Sun as electromagnetic radiation, which can be converted into heat or electricity.",
    "photovoltaic effect": "Generation of electrical voltage and current when absorbed light creates charge carriers that are separated and collected in a suitable device.",
    "solar cell": "Individual photovoltaic device converting incident light directly into electrical energy.",
    "PV string": "Group of photovoltaic modules connected in series to obtain a required DC operating voltage.",
    "PV array": "Collection of interconnected photovoltaic modules or strings forming a solar generating assembly.",
    "solar farm": "Large installation of photovoltaic arrays and associated electrical infrastructure supplying electricity to a site or grid.",
    "solar thermal energy": "Use of solar radiation to produce heat, distinct from direct photovoltaic electricity generation.",
    "concentrating solar power (CSP)": "Solar thermal generation using optical concentrators to produce high-temperature heat for power conversion or storage.",
    "nameplate PV capacity": "Sum of specified module DC power ratings or, if explicitly stated, inverter AC ratings; distinguish the rating basis.",
    "watt-peak (Wp)": "Rated DC photovoltaic output power at standard test conditions; not a unit of energy.",
    "photocarrier generation": "Creation of mobile charge carriers when a semiconductor absorbs photons of sufficient energy.",
    "electron-hole pair": "Electron excited to an available higher-energy state and the corresponding vacancy left in its original state.",
    "photocurrent": "Current arising from light-generated carriers collected by a photovoltaic device.",
    "photovoltage": "Electrical potential difference produced by illumination of a photovoltaic device.",
    "carrier recombination": "Process in which an electron and a hole annihilate as mobile carriers, releasing energy and reducing possible collected current.",
    "solar cell depletion region": "Region near a junction with relatively few mobile carriers and an internal electric field assisting charge separation.",
    "crystalline silicon PV (c-Si)": "Photovoltaic technology using crystalline silicon as the light-absorbing semiconductor.",
    "monocrystalline solar cell": "PV cell fabricated from a single-crystal silicon wafer.",
    "polycrystalline solar cell": "PV cell fabricated from silicon containing multiple crystal grains.",
    "thin-film photovoltaics": "PV technology using thin deposited semiconductor absorber layers rather than conventional thick silicon wafers.",
    "cadmium telluride (CdTe) PV": "Thin-film photovoltaic technology using cadmium telluride as an absorber semiconductor.",
    "copper indium gallium selenide (CIGS)": "Thin-film PV absorber technology based on copper, indium, gallium and selenium compounds.",
    "amorphous silicon PV": "Thin-film photovoltaic technology using noncrystalline silicon as an absorber.",
    "perovskite solar cell": "PV cell using an absorber with a perovskite-type crystal structure, commonly a metal-halide composition.",
    "organic photovoltaics (OPV)": "Solar cells using organic semiconductors to absorb light and collect charge.",
    "tandem solar cell": "PV device combining absorber junctions with different spectral responses to utilize sunlight more effectively.",
    "multijunction solar cell": "PV device with multiple light-absorbing junctions, usually selected to capture different photon-energy ranges.",
    "bifacial solar module": "Module capable of producing electricity from incident radiation on both front and rear surfaces.",
    "solar cell passivation": "Treatment of semiconductor surfaces or interfaces to reduce carrier recombination.",
    "anti-reflection coating": "Optical layer reducing reflection from a device surface to increase useful light coupling.",
    "solar irradiance": "Instantaneous solar radiant power incident per unit area, typically W/m².",
    "solar irradiation": "Solar radiant energy received per unit area over a stated interval, commonly kWh/m².",
    "insolation": "Integrated solar irradiation received over a specified period; distinguish from instantaneous irradiance.",
    "direct normal irradiance (DNI)": "Direct solar beam irradiance on a surface perpendicular to the Sun's rays.",
    "diffuse horizontal irradiance (DHI)": "Sky-scattered solar irradiance received by a horizontal surface, excluding the direct solar beam.",
    "global horizontal irradiance (GHI)": "Total solar irradiance on a horizontal surface: direct horizontal contribution plus diffuse horizontal irradiance.",
    "plane-of-array irradiance (POA)": "Total incident irradiance on the actual PV module plane, including applicable direct, diffuse and reflected components.",
    "solar zenith angle": "Angle between the direction to the Sun and the local vertical.",
    "solar elevation angle": "Angle of the Sun above the local horizontal; complement of the zenith angle.",
    "solar azimuth angle": "Horizontal angular direction of the Sun, measured using a stated reference and convention.",
    "array azimuth": "Horizontal compass orientation of a PV array's facing direction, under a stated angle convention.",
    "array tilt angle": "Inclination of the module plane relative to horizontal.",
    "solar declination": "Angular position of the Sun north or south of Earth's equatorial plane, varying with season.",
    "solar noon": "Local time when the Sun crosses the local meridian and reaches its daily highest elevation under ordinary conditions.",
    "air mass (AM)": "Relative optical path length of sunlight through the atmosphere compared with the reference vertical path.",
    "AM1.5G spectrum": "Standard global reference solar spectral distribution associated with air mass 1.5, used for terrestrial PV rating.",
    "peak sun hours": "Equivalent hours of irradiation at 1 kW/m²; daily irradiation of 5 kWh/m² corresponds to five peak sun hours.",
    "ground albedo": "Fraction of incident solar radiation reflected by the ground surface, relevant to rear-side and tilted-array irradiance.",
    "solar shading analysis": "Assessment of when and how nearby objects, terrain or other modules obstruct sunlight at a proposed array.",
    "pyranometer": "Instrument measuring broadband solar irradiance incident on a specified plane.",
    "pyrheliometer": "Instrument measuring direct normal solar irradiance through a narrow field of view while aligned toward the Sun.",
    "solar resource assessment": "Evaluation of available solar radiation and environmental conditions for energy-yield and feasibility estimates.",
    "PV current-voltage curve (I-V curve)": "Relationship between photovoltaic terminal current and voltage at specified irradiance, temperature and other conditions.",
    "PV power-voltage curve (P-V curve)": "PV output power as a function of terminal voltage; each point equals voltage multiplied by current on the corresponding I-V curve.",
    "open-circuit voltage (Voc)": "PV terminal voltage with no external current flowing, at specified conditions.",
    "short-circuit current (Isc)": "PV current at approximately zero terminal voltage, under specified irradiance and temperature.",
    "maximum power point (MPP)": "Operating point on the PV I-V curve at which the product of current and voltage is greatest.",
    "maximum power voltage (Vmp)": "Voltage at the specified maximum power point of a PV device.",
    "maximum power current (Imp)": "Current at the specified maximum power point of a PV device.",
    "maximum power (Pmp)": "Maximum available electrical output at given conditions, equal to Vmp × Imp.",
    "solar cell fill factor (FF)": "Ratio of maximum PV power to Voc × Isc under the same conditions, indicating I-V curve squareness.",
    "standard test conditions (STC)": "PV rating conditions of 1000 W/m² irradiance, 25 °C cell temperature and AM1.5G reference spectrum.",
    "nominal module operating temperature (NMOT)": "Module temperature rating obtained under specified reference environmental and operating conditions, distinct from STC cell temperature.",
    "nominal operating cell temperature (NOCT)": "Historical cell temperature characterization under specified outdoor reference conditions; not identical to every NMOT definition.",
    "PV temperature coefficient": "Relative or absolute change in a specified PV electrical parameter per degree of cell temperature change, under stated conditions.",
    "PV power temperature coefficient": "Fractional or percentage change in rated maximum power per degree Celsius, typically negative for crystalline silicon.",
    "PV series resistance": "Effective internal resistance producing voltage drop and power loss as PV current flows.",
    "PV shunt resistance": "Effective parallel leakage resistance in a PV equivalent circuit; lower values can reduce voltage and fill factor.",
    "single-diode PV model": "Equivalent circuit using a photocurrent source, diode and often series and shunt resistances to approximate the I-V relationship.",
    "PV conversion efficiency": "Ratio of electrical output power to incident optical power on a declared device area at specified conditions.",
    "quantum efficiency (PV)": "Ratio of collected charge carriers to incident or absorbed photons at a specified wavelength, depending on external or internal definition.",
    "external quantum efficiency (EQE)": "Collected charge carriers per incident photon at a specified wavelength.",
    "internal quantum efficiency (IQE)": "Collected charge carriers per absorbed photon at a specified wavelength.",
    "spectral response (PV)": "Photocurrent produced per unit incident optical power at a specified wavelength, commonly A/W.",
    "spectral mismatch": "Difference in device response due to the actual solar spectrum differing from the reference spectrum or measurement source.",
    "PV mismatch loss": "Power lost when interconnected cells or modules have unequal electrical characteristics or illumination.",
    "grid-connected PV system": "Solar generating system electrically interconnected with a utility grid through suitable equipment and approved interconnection.",
    "stand-alone PV system": "PV system supplying loads independently of a utility grid, often incorporating storage or another source.",
    "hybrid solar system": "PV installation integrated with another energy source or storage, with controls coordinating their operation.",
    "AC-coupled battery storage": "Storage connected to the PV system through the AC electrical network, normally using a separate bidirectional inverter.",
    "DC-coupled battery storage": "Storage connected through a DC link or DC conversion stage shared with or coordinated with PV generation.",
    "load profile": "Variation of electricity demand over time, used to evaluate system sizing and generation-load matching.",
    "solar self-consumption": "Portion of PV generation used on site rather than exported, using a stated treatment of storage.",
    "solar self-sufficiency": "Share of site electricity consumption supplied by on-site solar generation, with storage treatment explicitly defined.",
    "DC-to-AC ratio (ILR)": "Ratio of installed PV module DC nameplate power to inverter AC rated power; also called inverter loading ratio.",
    "PV string sizing": "Selection of series module count and parallel strings so voltage and current remain within equipment limits across expected conditions.",
    "cold-weather Voc": "PV string open-circuit voltage estimated at the lowest design cell temperature using module temperature coefficients.",
    "hot-weather Vmp": "PV string operating voltage at high expected cell temperature, checked against the inverter's tracking window.",
    "PV voltage window": "Range of acceptable DC operating voltages for a specified inverter, controller or conversion stage.",
    "PV conductor ampacity": "Allowable current of a PV conductor under its installation conditions, insulation rating and applicable adopted requirements.",
    "PV DC voltage drop": "Reduction in DC voltage along PV circuit conductors, determined by current and effective path resistance.",
    "PV string current": "Current carried by a series-connected module string, constrained by its operating point and component characteristics.",
    "PV combiner box": "Enclosure joining multiple PV source circuits into a combined output, with protective and disconnect equipment as applicable.",
    "PV junction box": "Module-mounted enclosure containing electrical terminations and often bypass diodes.",
    "PV bypass diode": "Diode allowing current to bypass a shaded or current-limited cell group under appropriate conditions, reducing reverse-bias stress.",
    "PV blocking diode": "Series diode used in certain PV designs to prevent unwanted reverse current; not required universally.",
    "PV charge controller": "Device regulating power transfer from PV to a battery or DC load within specified operating limits.",
    "maximum power point tracking (MPPT)": "Control process adjusting PV operating voltage or current to seek the available maximum-power point as conditions change.",
    "PWM solar charge controller": "Battery charge controller using switched duty-cycle control, typically without the independent voltage conversion of an MPPT controller.",
    "string inverter": "Inverter converting DC power from one or more PV strings into AC electricity.",
    "central inverter": "Large inverter serving many PV strings or a substantial section of a solar plant.",
    "power optimizer (PV)": "Module-level DC converter used to manage operating points and reduce some mismatch losses.",
    "module-level power electronics (MLPE)": "Electronic devices operating at individual module or small module-group level, such as optimizers or microinverters.",
    "inverter efficiency": "Ratio of useful AC output power to DC input power under stated operating conditions.",
    "inverter clipping": "Loss of potential PV energy when available DC power exceeds the inverter's allowed AC output or other conversion limit.",
    "inverter standby consumption": "Electricity consumed by an inverter while inactive or awaiting operating conditions.",
    "PV system single-line diagram": "Simplified schematic showing major generating, conversion, protection, disconnect and interconnection equipment.",
    "PV racking": "Structural support framework positioning and securing solar modules.",
    "roof-mounted PV": "Photovoltaic installation supported on a building roof, requiring structural and electrical compatibility.",
    "ground-mounted PV": "Photovoltaic installation supported by foundations or other systems on the ground.",
    "fixed-tilt array": "Array mounted at a constant tilt and azimuth rather than following the Sun.",
    "single-axis solar tracker": "Mounting system rotating modules around one axis to follow the Sun and increase available irradiation.",
    "dual-axis solar tracker": "Mounting system adjusting two independent angular axes to follow solar position.",
    "tracker backtracking": "Control strategy adjusting tracker angles away from ideal direct alignment to reduce inter-row shading.",
    "ground coverage ratio (GCR)": "Ratio of module-row width or collector area to allocated row spacing or ground area, under the stated geometric convention.",
    "inter-row shading": "Shadow cast by one module row onto another, varying with sun position and row geometry.",
    "ballasted solar mounting": "Mounting configuration using ballast weight to resist movement, subject to structural and environmental design.",
    "roof attachment flashing": "Weatherproofing detail at a roof penetration or attachment designed to manage water intrusion.",
    "PV wind uplift": "Upward aerodynamic loading on modules or mounting equipment due to wind.",
    "PV dead load": "Permanent weight of modules, racking and associated equipment imposed on a supporting structure.",
    "PV snow load": "Structural loading associated with snow accumulation and redistribution around a PV installation.",
    "building-integrated photovoltaics (BIPV)": "PV products designed to function as building components, such as roof or facade elements, while generating electricity.",
    "PV energy yield": "Electrical energy delivered by a PV system over a defined period, measured at a declared DC or AC boundary.",
    "PV specific yield": "Electrical energy generated per unit of installed nameplate PV capacity over a stated period, commonly kWh/kWp.",
    "PV reference yield": "Plane-of-array irradiation divided by reference irradiance, yielding equivalent full-irradiance hours.",
    "PV final yield": "Measured AC energy over a period divided by the declared DC nameplate capacity, expressed in equivalent rated-power hours.",
    "PV performance ratio (PR)": "Ratio of final yield to reference yield, indicating system performance relative to available plane-of-array irradiation.",
    "PV capacity factor": "Energy generated divided by rated power multiplied by period duration; specify whether the capacity is AC or DC.",
    "PV performance index": "Ratio of measured energy to energy predicted by a declared performance model for comparable conditions.",
    "PV availability": "Fraction of defined time or potential generation during which a PV system is capable of operation, under the stated measurement method.",
    "PV degradation rate": "Rate of persistent decline in PV performance over time under comparable conditions, often expressed as percent per year.",
    "PV soiling loss": "Reduction in output due to dust, dirt, pollen or other deposits obstructing light.",
    "PV thermal loss": "Reduction in available power attributable to operating temperature relative to a defined reference condition.",
    "PV curtailment": "Intentional limitation of generation below available output because of grid, export or plant constraints.",
    "PV auxiliary consumption": "Electricity used by plant support equipment such as tracking, controls, communications and cooling.",
    "PV energy simulation": "Model-based estimation of PV output from weather, geometry, module and inverter parameters and system losses.",
    "typical meteorological year (TMY)": "Weather dataset assembled to represent typical long-term monthly conditions rather than a particular historical year.",
    "PVWatts": "Solar energy estimation model and calculator originating at NREL, using simplified PV system performance assumptions.",
    "bifacial gain": "Additional PV energy attributable to rear-side light collection relative to a declared comparable monofacial or front-only baseline.",
    "PV hotspot": "Localized region of unusually elevated module temperature, potentially associated with shading, defects or electrical mismatch.",
    "light-induced degradation (LID)": "Initial or longer-term change in PV performance associated with illumination-related material mechanisms.",
    "potential-induced degradation (PID)": "PV performance degradation associated with voltage potential differences and leakage-related material or interface effects.",
    "authority having jurisdiction (AHJ)": "Organization, office or individual responsible for enforcing applicable codes or approving equipment and installations within its authority.",
    "PV building permit": "Authorization for specified construction work under the applicable local permitting process.",
    "PV electrical permit": "Authorization for electrical installation work subject to applicable local approval and inspection procedures.",
    "PV interconnection agreement": "Agreement with a utility or grid operator establishing conditions for connecting and operating a generating system.",
    "permission to operate (PTO)": "Utility or relevant operator authorization to begin interconnected operation after required approvals; procedures vary.",
    "PV site plan": "Drawing identifying property, proposed array location, equipment, access, setbacks and other relevant site features.",
    "PV zoning setback": "Required separation from a boundary or other feature established by applicable zoning or building rules.",
    "PV zoning variance": "Approved exception to an otherwise applicable zoning provision, subject to local procedures and criteria.",
    "PV fire access pathway": "Designated access space for emergency response on or around a PV installation, governed by applicable adopted requirements.",
    "PV equipment labeling": "Identification and warning markings communicating source circuits, disconnects, hazards and system information required for a specific installation.",
    "PV rapid shutdown": "Safety function reducing controlled PV circuit voltage or power within specified boundaries and time requirements, where applicable; modules can remain energized in light.",
    "PV DC disconnect": "Device providing a specified means to isolate a PV DC circuit; opening it does not necessarily de-energize all illuminated modules.",
    "PV AC disconnect": "Means of isolating the AC side of a PV conversion system from connected electrical equipment or the grid.",
    "PV ground-fault protection": "Equipment or functions detecting and responding to unintended current paths to ground, as applicable to the system.",
    "PV arc-fault protection": "Detection and response functions intended to mitigate specified electrical arcing hazards in PV circuits.",
    "PV equipment grounding": "Connection of exposed conductive equipment to the prescribed grounding and fault-current path.",
    "PV bonding": "Electrical connection of conductive equipment parts to establish continuity and the required fault-current path.",
    "PV anti-islanding": "Protection preventing a grid-connected inverter from unintentionally energizing an isolated utility section, under specified conditions.",
    "PV commissioning": "Documented verification that installed equipment, settings, safety functions and performance meet approved design requirements before operation.",
    "PV as-built drawing": "Record of the actual installed equipment layout and electrical connections after construction or modification.",
    "PV code compliance": "Conformity to applicable adopted electrical, building, fire and other requirements in the installation jurisdiction; edition and amendments matter.",
    "PV listed equipment": "Equipment evaluated and identified by a recognized certification organization for specified conditions and uses; listing does not alone prove installation compliance.",
    "PV capital expenditure (CAPEX)": "Upfront project investment including equipment, installation, engineering and other defined development costs.",
    "PV operating expenditure (OPEX)": "Recurring expenses for operating and maintaining a solar system, as defined by project accounting.",
    "PV levelized cost of electricity (LCOE)": "Discounted lifetime costs divided by discounted lifetime energy generation under declared financial and technical assumptions.",
    "solar simple payback period": "Time for undiscounted accumulated net savings to equal the initial net investment, under stated assumptions.",
    "solar net metering": "Billing mechanism crediting exported generation against consumption according to applicable utility and regulatory rules.",
    "solar net billing": "Arrangement separately valuing imported electricity and exported generation, potentially at different rates.",
    "solar power purchase agreement (PPA)": "Contract for buying solar-generated electricity under specified pricing, term, delivery and other conditions.",
    "solar feed-in tariff": "Compensation schedule for qualifying renewable electricity exported to the grid under a particular program.",
    "solar export limit": "Maximum permitted grid export power under an interconnection agreement or configured control system.",
    "solar energy arbitrage": "Using storage or controllable demand to shift energy use or exports between periods with different electricity values.",
    "solar demand-charge reduction": "Reducing billed peak electricity demand through PV generation, storage or load management where the tariff and timing permit.",
    "solar capacity credit": "Contribution of solar generation to system reliability or resource adequacy, dependent on the grid, timing and evaluation method.",
    "solar generation forecast": "Estimate of future solar power or energy using weather predictions, site conditions and plant models.",
    "solar-plus-storage": "Integrated PV and energy-storage installation designed to shift energy delivery, manage export or support other services."
}
LEXICON_68_METADATA = {
    "solar energy": {
        "category": "Photovoltaics — PV fundamentals",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "photovoltaic effect": {
        "category": "Photovoltaics — PV fundamentals",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "solar cell": {
        "category": "Photovoltaics — PV fundamentals",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "PV string": {
        "category": "Photovoltaics — PV fundamentals",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "PV array": {
        "category": "Photovoltaics — PV fundamentals",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "solar farm": {
        "category": "Photovoltaics — PV fundamentals",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "solar thermal energy": {
        "category": "Photovoltaics — PV fundamentals",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "concentrating solar power (CSP)": {
        "category": "Photovoltaics — PV fundamentals",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "nameplate PV capacity": {
        "category": "Photovoltaics — PV fundamentals",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "watt-peak (Wp)": {
        "category": "Photovoltaics — PV fundamentals",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "photocarrier generation": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "electron-hole pair": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "photocurrent": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "photovoltage": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "carrier recombination": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "solar cell depletion region": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "crystalline silicon PV (c-Si)": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "monocrystalline solar cell": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "polycrystalline solar cell": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "thin-film photovoltaics": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "cadmium telluride (CdTe) PV": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "copper indium gallium selenide (CIGS)": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "amorphous silicon PV": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "perovskite solar cell": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "organic photovoltaics (OPV)": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "tandem solar cell": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "multijunction solar cell": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "bifacial solar module": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "solar cell passivation": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "anti-reflection coating": {
        "category": "Photovoltaics — Cell physics and technologies",
        "source_title": "U.S. DOE — Solar Photovoltaic Cell Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics"
    },
    "solar irradiance": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "solar irradiation": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "insolation": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "direct normal irradiance (DNI)": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "diffuse horizontal irradiance (DHI)": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "global horizontal irradiance (GHI)": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "plane-of-array irradiance (POA)": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "solar zenith angle": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "solar elevation angle": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "solar azimuth angle": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "array azimuth": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "array tilt angle": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "solar declination": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "solar noon": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "air mass (AM)": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "AM1.5G spectrum": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "peak sun hours": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "ground albedo": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "solar shading analysis": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "pyranometer": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "pyrheliometer": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "solar resource assessment": {
        "category": "Photovoltaics — Solar resource and site assessment",
        "source_title": "U.S. DOE — Solar Radiation Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-radiation-basics"
    },
    "PV current-voltage curve (I-V curve)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "PV power-voltage curve (P-V curve)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "open-circuit voltage (Voc)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "short-circuit current (Isc)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "maximum power point (MPP)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "maximum power voltage (Vmp)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "maximum power current (Imp)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "maximum power (Pmp)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "solar cell fill factor (FF)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "standard test conditions (STC)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "nominal module operating temperature (NMOT)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "nominal operating cell temperature (NOCT)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "PV temperature coefficient": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "PV power temperature coefficient": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "PV series resistance": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "PV shunt resistance": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "single-diode PV model": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "PV conversion efficiency": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "quantum efficiency (PV)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "external quantum efficiency (EQE)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "internal quantum efficiency (IQE)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "spectral response (PV)": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "spectral mismatch": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "PV mismatch loss": {
        "category": "Photovoltaics — PV electrical characteristics",
        "source_title": "Sandia PVPMC — Sandia PV Array Performance Model",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/2-dc-module-iv/point-value-models/sandia-pv-array-performance-model/"
    },
    "grid-connected PV system": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "stand-alone PV system": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "hybrid solar system": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "AC-coupled battery storage": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "DC-coupled battery storage": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "load profile": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "solar self-consumption": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "solar self-sufficiency": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "DC-to-AC ratio (ILR)": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "PV string sizing": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "cold-weather Voc": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "hot-weather Vmp": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "PV voltage window": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "PV conductor ampacity": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "PV DC voltage drop": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "PV string current": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "PV combiner box": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "PV junction box": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "PV bypass diode": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "PV blocking diode": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "PV charge controller": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "maximum power point tracking (MPPT)": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "PWM solar charge controller": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "string inverter": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "central inverter": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "power optimizer (PV)": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "module-level power electronics (MLPE)": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "inverter efficiency": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "inverter clipping": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "inverter standby consumption": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "PV system single-line diagram": {
        "category": "Photovoltaics — Electrical design and system sizing",
        "source_title": "University at Buffalo — Solar Energy and Electrical System Design",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-electrical-system-design.html"
    },
    "PV racking": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "roof-mounted PV": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "ground-mounted PV": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "fixed-tilt array": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "single-axis solar tracker": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "dual-axis solar tracker": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "tracker backtracking": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "ground coverage ratio (GCR)": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "inter-row shading": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "ballasted solar mounting": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "roof attachment flashing": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "PV wind uplift": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "PV dead load": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "PV snow load": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "building-integrated photovoltaics (BIPV)": {
        "category": "Photovoltaics — Mounting and mechanical design",
        "source_title": "U.S. DOE — Solar Photovoltaic System Design Basics",
        "source_url": "https://www.energy.gov/cmei/systems/solar-photovoltaic-system-design-basics"
    },
    "PV energy yield": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PV specific yield": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PV reference yield": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PV final yield": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PV performance ratio (PR)": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PV capacity factor": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PV performance index": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PV availability": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PV degradation rate": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PV soiling loss": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PV thermal loss": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PV curtailment": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PV auxiliary consumption": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PV energy simulation": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "typical meteorological year (TMY)": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PVWatts": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "bifacial gain": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "PV hotspot": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "light-induced degradation (LID)": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "potential-induced degradation (PID)": {
        "category": "Photovoltaics — Performance and yield",
        "source_title": "Sandia PVPMC — Modeling Guide",
        "source_url": "https://pvpmc.sandia.gov/modeling-guide/"
    },
    "authority having jurisdiction (AHJ)": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV building permit": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV electrical permit": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV interconnection agreement": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "permission to operate (PTO)": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV site plan": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV zoning setback": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV zoning variance": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV fire access pathway": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV equipment labeling": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV rapid shutdown": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV DC disconnect": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV AC disconnect": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV ground-fault protection": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV arc-fault protection": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV equipment grounding": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV bonding": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV anti-islanding": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV commissioning": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV as-built drawing": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV code compliance": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV listed equipment": {
        "category": "Photovoltaics — Safety, permitting and compliance",
        "source_title": "University at Buffalo — Solar Energy Codes, Permitting and Zoning",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-codes-permitting-zoning.html"
    },
    "PV capital expenditure (CAPEX)": {
        "category": "Photovoltaics — Economics and grid integration",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "PV operating expenditure (OPEX)": {
        "category": "Photovoltaics — Economics and grid integration",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "PV levelized cost of electricity (LCOE)": {
        "category": "Photovoltaics — Economics and grid integration",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "solar simple payback period": {
        "category": "Photovoltaics — Economics and grid integration",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "solar net metering": {
        "category": "Photovoltaics — Economics and grid integration",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "solar net billing": {
        "category": "Photovoltaics — Economics and grid integration",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "solar power purchase agreement (PPA)": {
        "category": "Photovoltaics — Economics and grid integration",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "solar feed-in tariff": {
        "category": "Photovoltaics — Economics and grid integration",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "solar export limit": {
        "category": "Photovoltaics — Economics and grid integration",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "solar energy arbitrage": {
        "category": "Photovoltaics — Economics and grid integration",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "solar demand-charge reduction": {
        "category": "Photovoltaics — Economics and grid integration",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "solar capacity credit": {
        "category": "Photovoltaics — Economics and grid integration",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "solar generation forecast": {
        "category": "Photovoltaics — Economics and grid integration",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    },
    "solar-plus-storage": {
        "category": "Photovoltaics — Economics and grid integration",
        "source_title": "University at Buffalo — Solar Energy Systems Overview",
        "source_url": "https://www.buffalo.edu/tcie/professional-education/course-catalog/course-list/solar-energy-series/solar-energy-systems-overview.html"
    }
}

_seen_68 = {_term_key(term) for term in BitcoinTerminology}
LEXICON_68_SKIPPED = []
for _term, _definition in LEXICON_68_TERMS.items():
    _key = _term_key(_term)
    if not _key or _key in _seen_68:
        LEXICON_68_SKIPPED.append(_term)
        continue
    BitcoinTerminology[_term] = _definition
    _seen_68.add(_key)
LEXICON_68_ADDED = len(LEXICON_68_TERMS) - len(LEXICON_68_SKIPPED)

# Version 70: the laws of thermodynamics. Rewrites the terse Lexicon66 first-law
# entry in plain language and adds the zeroth, second and third laws, an
# overview entry and the three concepts they rely on.
_OPENSTAX_CP2E = "https://openstax.org/books/college-physics-2e/pages/"
LEXICON_70_REVISED = {
    "first law of thermodynamics": "The first law of thermodynamics is the law of conservation of energy applied to heat and work: energy cannot be created or destroyed, only moved from place to place or converted from one form to another. For a closed system, the change in its internal energy equals the heat added to it minus the work it does on its surroundings (ΔU = Q − W). If a system takes in heat and does no work, all of that heat stays in the system as internal energy, which usually shows up as a rise in temperature. For a machine running in a repeating cycle, which ends each cycle in the same state, the net heat it takes in equals the net work it puts out. The law says energy is always accounted for; it does not say which way heat will flow or how much of it can become work. Those limits come from the second law.",
}

LEXICON_70_TERMS = {
    "laws of thermodynamics": "The laws of thermodynamics are four basic rules about energy, heat and temperature. Zeroth law: if two systems are each in thermal equilibrium with a third, they are in equilibrium with each other, which is what makes temperature measurable. First law: energy is conserved, so the change in a system's internal energy equals the heat added minus the work done (ΔU = Q − W). Second law: heat flows on its own only from hot to cold, and the total entropy of an isolated system never decreases, so no heat engine can turn all of its heat into work. Third law: the entropy of a perfect crystal approaches zero as its temperature approaches absolute zero, a temperature that can be approached but never actually reached.",
    "zeroth law of thermodynamics": "The zeroth law of thermodynamics states that if two systems are each in thermal equilibrium with a third system, they are also in thermal equilibrium with each other. Thermal equilibrium means that when the systems are in thermal contact, no net heat flows between them because they are at the same temperature. This is what makes temperature a real, measurable quantity. A thermometer (the third system) that settles to the same reading on two objects shows that those objects are at the same temperature, without ever putting them in contact with each other. It is called the \"zeroth\" law because it was formally named in the 1930s, after the first, second and third laws, but it is more basic than all of them.",
    "second law of thermodynamics": "The second law of thermodynamics sets the direction of natural processes. Heat flows on its own only from a hotter object to a colder one, never the reverse. No engine operating in a cycle can convert heat completely into work: some heat must always be rejected to a colder reservoir. Equivalently, the total entropy of an isolated system never decreases. Real, irreversible processes such as friction, mixing and heat flowing across a temperature difference always increase it, and only idealized reversible processes leave it unchanged. Moving heat from cold to hot, as a refrigerator, chiller or heat pump does, is possible only by supplying work from outside. The law also caps the efficiency of any heat engine at the Carnot efficiency: 1 − (cold temperature ÷ hot temperature), with both temperatures in kelvin.",
    "third law of thermodynamics": "The third law of thermodynamics states that the entropy of a perfect crystal of a pure substance approaches zero as its temperature approaches absolute zero (0 K, −273.15 °C), because at that limit the substance can be arranged in only one way. A practical consequence is that absolute zero cannot be reached in any finite number of steps. Each cooling stage removes less entropy than the one before, so a sample can be brought extremely close to 0 K but never exactly to it. The law also gives entropy a fixed zero point, so absolute entropy values (not just changes) can be measured and tabulated for substances.",
    "entropy": "Entropy (symbol S, unit joules per kelvin) measures how spread out a system's energy is. Statistically, it counts how many microscopic arrangements of particles are consistent with the system's overall state. For a reversible process at absolute temperature T, the change in entropy equals the heat transferred divided by that temperature (ΔS = Q/T). Entropy depends only on a system's current state, not on how it got there. In an isolated system it never decreases. Irreversible processes such as friction, mixing, combustion or heat flowing from hot to cold always increase it, and the higher the entropy, the less of the system's energy is available to do useful work.",
    "thermal equilibrium": "Thermal equilibrium is the state in which two or more systems in thermal contact stop exchanging net heat because they have reached the same temperature. When a hot object and a cold object are placed together, heat flows from the hot one to the cold one until their temperatures meet. After that, energy still moves back and forth at the molecular level, but equally in both directions, so both temperatures stay constant.",
    "absolute zero": "Absolute zero is the lowest possible temperature: 0 kelvin, equal to −273.15 °C or −459.67 °F. At absolute zero a system is in its lowest-energy state, with the least possible thermal motion; particles keep only their quantum zero-point energy. Plots of gas pressure against temperature, measured at constant volume, all extend back to this same temperature. It is the zero point of the kelvin scale. By the third law of thermodynamics it can be approached extremely closely but never actually reached.",
}

LEXICON_70_METADATA = {
    "first law of thermodynamics": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax College Physics 2e — 15.1 The First Law of Thermodynamics",
        "source_url": _OPENSTAX_CP2E + "15-1-the-first-law-of-thermodynamics",
        "why_it_matters": "Every watt of electricity a mining rig draws ends up as heat. Hashing does not destroy energy; it converts it. A 3,500 W ASIC is effectively a 3,500 W heater, so fans, immersion tanks, hydro loops and heat-reuse systems must be sized to remove all of the power that goes in.",
    },
    "laws of thermodynamics": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax College Physics 2e — Ch. 15 Introduction to Thermodynamics",
        "source_url": _OPENSTAX_CP2E + "15-introduction-to-thermodynamics",
        "why_it_matters": "Together they govern every link in a mining site's energy chain: the turbine or generator burning fuel, the ASIC turning electricity into hashes and heat, and the cooling system that has to carry that heat away.",
    },
    "zeroth law of thermodynamics": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax College Physics 2e — 13.1 Temperature",
        "source_url": _OPENSTAX_CP2E + "13-1-temperature",
        "why_it_matters": "It is the principle behind every temperature reading on a mining floor or in a data center. Chip sensors, inlet and outlet air probes and coolant thermocouples all report the temperature they reach in equilibrium with whatever they touch.",
    },
    "second law of thermodynamics": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax College Physics 2e — 15.3 Introduction to the Second Law of Thermodynamics",
        "source_url": _OPENSTAX_CP2E + "15-3-introduction-to-the-second-law-of-thermodynamics-heat-engines-and-their-efficiency",
        "why_it_matters": "It explains why chillers and heat pumps always need extra power, and why miner waste heat is low-grade. Heat at about 60 °C can warm buildings, greenhouses or water, but with surroundings at 20 °C even a perfect engine could turn only about 12% of it back into work. It also sets the efficiency ceiling for the gas turbines and generators that power off-grid sites.",
    },
    "third law of thermodynamics": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax Chemistry 2e — 16.3 The Second and Third Laws of Thermodynamics",
        "source_url": "https://openstax.org/books/chemistry-2e/pages/16-3-the-second-and-third-laws-of-thermodynamics",
        "why_it_matters": "It explains why cooling gets harder and costlier the colder you go. It matters most for cryogenics, superconducting magnets and quantum computers, which run within a fraction of a degree of absolute zero.",
    },
    "entropy": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax College Physics 2e — 15.6 Entropy and the Second Law of Thermodynamics",
        "source_url": _OPENSTAX_CP2E + "15-6-entropy-and-the-second-law-of-thermodynamics-disorder-and-the-unavailability-of-energy",
        "why_it_matters": "It is why energy quality matters. A megawatt-hour of electricity can do almost any job, but the same energy spread out as warm exhaust air from a mine can never be fully turned back into useful work.",
    },
    "thermal equilibrium": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax College Physics 2e — 13.1 Temperature",
        "source_url": _OPENSTAX_CP2E + "13-1-temperature",
        "why_it_matters": "Thermocouples, probes and chip sensors read correctly only once they reach thermal equilibrium with what they measure, which is why sensors need firm thermal contact and time to settle.",
    },
    "absolute zero": {
        "category": "Foundations — Thermal physics",
        "source_title": "OpenStax College Physics 2e — 13.1 Temperature",
        "source_url": _OPENSTAX_CP2E + "13-1-temperature",
        "why_it_matters": "Thermodynamic formulas such as the ideal gas law and Carnot efficiency need temperatures measured from absolute zero, in kelvin. Plugging in Celsius values gives wrong answers.",
    },
}

for _term, _definition in LEXICON_70_REVISED.items():
    if _term not in BitcoinTerminology:
        raise RuntimeError(f"Lexicon70 revises a missing term: {_term}")
    BitcoinTerminology[_term] = _definition

_seen_70 = {_term_key(term) for term in BitcoinTerminology}
LEXICON_70_SKIPPED = []
for _term, _definition in LEXICON_70_TERMS.items():
    _key = _term_key(_term)
    if not _key or _key in _seen_70:
        LEXICON_70_SKIPPED.append(_term)
        continue
    BitcoinTerminology[_term] = _definition
    _seen_70.add(_key)
LEXICON_70_ADDED = len(LEXICON_70_TERMS) - len(LEXICON_70_SKIPPED)


# Headless verification avoids creating a Tkinter window.
if __name__ == "__main__" and "--check" in __import__("sys").argv:
    assert set(LEXICON_65_TERMS) == set(LEXICON_65_METADATA)
    assert not LEXICON_65_SKIPPED, LEXICON_65_SKIPPED
    assert set(LEXICON_66_TERMS) == set(LEXICON_66_METADATA)
    assert not LEXICON_66_SKIPPED, LEXICON_66_SKIPPED
    assert set(LEXICON_67_TERMS) == set(LEXICON_67_METADATA)
    assert not LEXICON_67_SKIPPED, LEXICON_67_SKIPPED
    assert set(LEXICON_68_TERMS) == set(LEXICON_68_METADATA)
    assert not LEXICON_68_SKIPPED, LEXICON_68_SKIPPED
    assert LEXICON_63_SKIPPED == ["ideality factor"], LEXICON_63_SKIPPED
    assert set(LEXICON_70_TERMS) | set(LEXICON_70_REVISED) == set(LEXICON_70_METADATA)
    assert not LEXICON_70_SKIPPED, LEXICON_70_SKIPPED
    for _term, _definition in LEXICON_70_REVISED.items():
        assert BitcoinTerminology[_term] == _definition, _term
    assert all(isinstance(value, str) for value in BitcoinTerminology.values())
    print(f"Lexicon70: {len(BitcoinTerminology)} total dictionary keys; "
          f"{LEXICON_70_ADDED} thermodynamics entries added, {len(LEXICON_70_REVISED)} rewritten; "
          f"{len(LEXICON_63_SKIPPED)} Lexicon63 duplicate kept from the base dictionary")
    raise SystemExit(0)


import base64
import hashlib
import io
import json
import math
import queue
import random
import threading
import urllib.request
import webbrowser
from tkinter import font as tkfont
from urllib.parse import quote_plus

try:  # Optional: Pillow shows JPEG photos and video thumbnails inline.
    from PIL import Image as _PILImage, ImageTk as _PILImageTk
except Exception:  # pragma: no cover - depends on the user's install
    _PILImage = _PILImageTk = None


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
ALL_TERMS = [term for term, _aliases in SEARCH_INDEX]

# Newest source layer first; a layer only describes terms it actually added.
_SOURCE_LAYERS = (
    (LEXICON_70_METADATA, LEXICON_70_SKIPPED),
    (LEXICON_68_METADATA, LEXICON_68_SKIPPED),
    (LEXICON_67_METADATA, LEXICON_67_SKIPPED),
    (LEXICON_66_METADATA, LEXICON_66_SKIPPED),
    (LEXICON_65_METADATA, LEXICON_65_SKIPPED),
    (LEXICON_64_METADATA, LEXICON_64_SKIPPED),
    (LEXICON_63_METADATA, LEXICON_63_SKIPPED),
)


def term_source(term):
    for metadata, skipped in _SOURCE_LAYERS:
        if term in metadata and term not in skipped:
            return metadata[term]
    return None


def term_category(term):
    """(short domain label, full category) for list rows and the reading card."""
    source = term_source(term)
    if source is None:
        return "Core lexicon", "Core lexicon — Bitcoin mining and technology"
    category = source.get("category")
    if not category:
        return "BitcoinVersus.Tech lesson", "BitcoinVersus.Tech technical lesson"
    return category.split(" — ")[0], category


# -----------------------------------------------------------------------------
# MEDIA  (pictures + videos per term; data in lexicon_media.json)
# -----------------------------------------------------------------------------
MEDIA_FILE = _here / "lexicon_media.json"
try:
    MEDIA = json.loads(MEDIA_FILE.read_text(encoding="utf-8")).get("terms", {})
except (OSError, ValueError):
    MEDIA = {}
CACHE_DIR = Path.home() / ".lexicon_cache"
USER_AGENT = "TheLexicon/70 (+https://github.com/1freetech/Lexicon)"
_media_results = queue.Queue()


def _cached_fetch(url):
    """Download once, then serve from ~/.lexicon_cache (works offline afterwards)."""
    name = hashlib.sha1(url.encode("utf-8")).hexdigest()
    path = CACHE_DIR / name
    if path.is_file() and path.stat().st_size:
        return path.read_bytes()
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=15) as response:
        data = response.read(8 * 1024 * 1024)
    try:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    except OSError:
        pass
    return data


def youtube_search_url(term):
    return "https://www.youtube.com/results?search_query=" + quote_plus(term + " explained")


def commons_search_url(term):
    return ("https://commons.wikimedia.org/w/index.php?title=Special:MediaSearch&type=image&search="
            + quote_plus(term))


# -----------------------------------------------------------------------------
# WINDOW + THEME  (v69: sleek two-pane redesign)
# -----------------------------------------------------------------------------
root = tk.Tk()
root.title("The Lexicon — v70")
root.geometry("1140x740")
root.minsize(880, 560)
for _icon in (_here / "lexicon_icon.png", _here / "packaging" / "lexicon_icon.png"):
    if _icon.is_file():
        try:
            root.iconphoto(True, tk.PhotoImage(file=str(_icon)))
        except tk.TclError:
            pass
        break

BG = "#07090a"          # app background
SURFACE = "#0c1011"     # panels
CARD = "#10161a"        # cards
RAISED = "#172026"      # hover / inputs
BORDER = "#1d2a27"
TEXT = "#e9f2ec"
MUTED = "#7f8e87"
FAINT = "#46534e"
GREEN = "#39ff14"       # signature neon
GREEN_DIM = "#2bbf10"
GREEN_SOFT = "#11300a"  # selection wash
LINK = "#5ee7ff"

root.configure(bg=BG)


def pick_family(candidates, fallback):
    installed = {name.casefold(): name for name in tkfont.families(root)}
    for name in candidates:
        if name.casefold() in installed:
            return installed[name.casefold()]
    return fallback


SANS = pick_family(("Inter", "Segoe UI Variable Display", "Segoe UI", "SF Pro Display",
                    "Helvetica Neue", "Ubuntu", "Cantarell", "DejaVu Sans"), "Helvetica")
MONO = pick_family(("JetBrains Mono", "Cascadia Code", "Cascadia Mono", "SF Mono", "Menlo",
                    "Consolas", "DejaVu Sans Mono"), "Courier")

style = ttk.Style()
try:
    style.theme_use("clam")
except tk.TclError:
    pass
style.configure("Lexicon.Vertical.TScrollbar", background=RAISED, troughcolor=CARD,
                bordercolor=CARD, lightcolor=RAISED, darkcolor=RAISED, arrowcolor=MUTED,
                gripcount=0, relief="flat", arrowsize=11)
style.map("Lexicon.Vertical.TScrollbar", background=[("active", FAINT)])


def round_rect(canvas, x1, y1, x2, y2, radius, **kwargs):
    """Rounded rectangle as a smoothed polygon (Tk has no native rounded corners)."""
    r = max(0, min(radius, (x2 - x1) / 2, (y2 - y1) / 2))
    points = (x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
              x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1)
    return canvas.create_polygon(points, smooth=True, **kwargs)


class RoundedPanel(tk.Canvas):
    """Canvas that draws a rounded card and hosts an inner frame inside it."""

    def __init__(self, parent, fill=CARD, outline=BORDER, radius=16, pad=10, **kwargs):
        super().__init__(parent, bg=parent["bg"], highlightthickness=0, bd=0, **kwargs)
        self.fill, self.outline, self.radius, self.pad = fill, outline, radius, pad
        self.inner = tk.Frame(self, bg=fill)
        self._window = self.create_window(pad, pad, window=self.inner, anchor="nw")
        self.bind("<Configure>", self._redraw)

    def set_outline(self, color):
        self.outline = color
        self.itemconfigure("card", outline=color)

    def _redraw(self, event):
        self.delete("card")
        round_rect(self, 1, 1, event.width - 2, event.height - 2, self.radius,
                   fill=self.fill, outline=self.outline, width=1.5, tags=("card",))
        self.tag_lower("card")
        self.coords(self._window, self.pad, self.pad)
        self.itemconfigure(self._window, width=max(1, event.width - 2 * self.pad),
                           height=max(1, event.height - 2 * self.pad))


class FlatButton(tk.Label):
    """Pill-style text button with hover state."""

    def __init__(self, parent, text, command, primary=False):
        self.normal = (GREEN, BG) if primary else (RAISED, TEXT)
        self.hover = (GREEN_DIM, BG) if primary else (FAINT, TEXT)
        super().__init__(parent, text=text, bg=self.normal[0], fg=self.normal[1],
                         font=(SANS, 9, "bold"), padx=12, pady=5, cursor="hand2")
        self.command = command
        self.bind("<Enter>", lambda _e: self.config(bg=self.hover[0], fg=self.hover[1]))
        self.bind("<Leave>", lambda _e: self.config(bg=self.normal[0], fg=self.normal[1]))
        self.bind("<Button-1>", lambda _e: self.command())


class ResultList:
    """Canvas-drawn result list: two-line rows, hover wash and an accent bar."""

    ROW_H = 50

    def __init__(self, parent, on_choose):
        self.on_choose = on_choose
        self.canvas = tk.Canvas(parent, bg=CARD, highlightthickness=0, bd=0, takefocus=1,
                                yscrollincrement=self.ROW_H // 2)
        self.items = []
        self.index = -1
        self.hover = -1
        self.title_font = tkfont.Font(root=root, family=SANS, size=11)
        self.bold_font = tkfont.Font(root=root, family=SANS, size=11, weight="bold")
        c = self.canvas
        c.bind("<Configure>", lambda _e: self.redraw())
        c.bind("<Motion>", self._motion)
        c.bind("<Leave>", lambda _e: self._set_hover(-1))
        c.bind("<Button-1>", self._click)
        c.bind("<Up>", lambda _e: self.move(-1))
        c.bind("<Down>", lambda _e: self.move(1))
        c.bind("<Prior>", lambda _e: self.move(-8))
        c.bind("<Next>", lambda _e: self.move(8))
        c.bind("<Home>", lambda _e: self.select(0))
        c.bind("<End>", lambda _e: self.select(len(self.items) - 1))
        c.bind("<Return>", lambda _e: self._choose_current())

    def set_items(self, items):
        self.items = list(items)
        self.index = -1
        self.hover = -1
        self.canvas.yview_moveto(0)
        self.redraw()

    def _fit(self, text, font, width):
        if font.measure(text) <= width:
            return text
        while text and font.measure(text + "…") > width:
            text = text[:-1]
        return text + "…"

    def redraw(self):
        c = self.canvas
        c.delete("all")
        width = max(c.winfo_width(), 160)
        if not self.items:
            c.create_text(width / 2, 60, text="No matches", fill=MUTED, font=(SANS, 11))
            c.create_text(width / 2, 84, text="Try fewer letters or an acronym",
                          fill=FAINT, font=(SANS, 9))
            c.configure(scrollregion=(0, 0, width, 120))
            return
        for i, (term, label) in enumerate(self.items):
            top = i * self.ROW_H
            selected, hovered = i == self.index, i == self.hover
            if selected:
                round_rect(c, 4, top + 3, width - 4, top + self.ROW_H - 3, 10,
                           fill=GREEN_SOFT, outline="")
                round_rect(c, 6, top + 12, 10, top + self.ROW_H - 12, 2, fill=GREEN, outline="")
            elif hovered:
                round_rect(c, 4, top + 3, width - 4, top + self.ROW_H - 3, 10,
                           fill=RAISED, outline="")
            font = self.bold_font if selected else self.title_font
            c.create_text(20, top + 18, anchor="w", font=font,
                          text=self._fit(term, font, width - 34),
                          fill=GREEN if selected else TEXT)
            c.create_text(20, top + 35, anchor="w", font=(SANS, 8), text=label.upper(),
                          fill=GREEN_DIM if selected else FAINT)
        c.configure(scrollregion=(0, 0, width, len(self.items) * self.ROW_H + 6))

    def _row_at(self, y):
        row = int(self.canvas.canvasy(y) // self.ROW_H)
        return row if 0 <= row < len(self.items) else -1

    def _set_hover(self, row):
        if row != self.hover:
            self.hover = row
            self.redraw()

    def _motion(self, event):
        self._set_hover(self._row_at(event.y))

    def _click(self, event):
        self.canvas.focus_set()
        row = self._row_at(event.y)
        if row >= 0:
            self.select(row)

    def _wheel(self, event):
        steps = -1 if event.delta > 0 else 1
        self.canvas.yview_scroll(steps * 2, "units")

    def _ensure_visible(self, row):
        total = max(1, len(self.items) * self.ROW_H + 6)
        top = self.canvas.canvasy(0)
        height = self.canvas.winfo_height()
        y = row * self.ROW_H
        if y < top:
            self.canvas.yview_moveto(y / total)
        elif y + self.ROW_H > top + height:
            self.canvas.yview_moveto((y + self.ROW_H - height) / total)

    def select(self, row):
        if not self.items:
            return "break"
        row = max(0, min(row, len(self.items) - 1))
        self.index = row
        self.redraw()
        self._ensure_visible(row)
        self.on_choose(self.items[row][0])
        return "break"

    def move(self, step):
        return self.select((self.index if self.index >= 0 else -1) + step)

    def _choose_current(self):
        if self.index >= 0:
            self.on_choose(self.items[self.index][0])
        return "break"

    def focus(self):
        if self.items:
            self.canvas.focus_set()
            if self.index < 0:
                self.select(0)


# -----------------------------------------------------------------------------
# STATE
# -----------------------------------------------------------------------------
entry_var = tk.StringVar()
status_var = tk.StringVar(value="")
list_title_var = tk.StringVar(value="EXPLORE")
chip_var = tk.StringVar(value="")
title_var = tk.StringVar(value="")
category_var = tk.StringVar(value="")
source_title_var = tk.StringVar(value="")
state = {"term": None, "url": None, "recent": [], "media_token": 0}
_media_refs = []  # keep PhotoImage objects alive while shown
_wrapping_labels = []  # (label, right margin) re-wrapped when the media column resizes


# -----------------------------------------------------------------------------
# SEARCH LOGIC (unchanged ranking from v63–v68)
# -----------------------------------------------------------------------------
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


def rows_for(terms):
    return [(term, term_category(term)[0]) for term in terms]


def explore():
    picks = random.sample(ALL_TERMS, min(30, len(ALL_TERMS)))
    recent = [t for t in state["recent"] if t in BitcoinTerminology]
    terms = recent + [t for t in picks if t not in recent]
    list_title_var.set("RECENT + EXPLORE" if recent else "EXPLORE")
    status_var.set("Shuffle for new picks")
    results.set_items(rows_for(terms[:36]))


def update_suggestions(*_args):
    raw = entry_var.get().strip()
    search = normalize(raw)
    clear_button.grid() if raw else clear_button.grid_remove()
    if not search:
        explore()
        return
    if raw.startswith('"') and raw.endswith('"'):
        term = NORMALIZED_LOOKUP.get(normalize(raw.strip('"')))
        matches = [term] if term else []
    else:
        matches = ranked_matches(search)
    fuzzy = False
    if not matches:
        close = difflib.get_close_matches(search, NORMALIZED_KEYS, n=8, cutoff=0.35)
        matches = [NORMALIZED_LOOKUP[key] for key in close]
        fuzzy = bool(matches)
    visible = matches[:60]
    list_title_var.set("DID YOU MEAN" if fuzzy else "RESULTS")
    if not matches:
        status_var.set("0 matches")
    elif len(matches) > len(visible):
        status_var.set(f"{len(visible)} of {len(matches):,}")
    else:
        status_var.set(f"{len(matches)} match{'es' if len(matches) != 1 else ''}")
    results.set_items(rows_for(visible))
    exact = NORMALIZED_LOOKUP.get(search)
    if exact:
        results.select(visible.index(exact)) if exact in visible else show_term(exact)


# -----------------------------------------------------------------------------
# READING CARD
# -----------------------------------------------------------------------------
def highlight_query():
    body.tag_remove("match", "1.0", tk.END)
    needle = entry_var.get().strip().strip('"')
    if len(needle) < 2:
        return
    start = "1.0"
    while True:
        start = body.search(needle, start, stopindex=tk.END, nocase=True)
        if not start:
            break
        end = f"{start}+{len(needle)}c"
        body.tag_add("match", start, end)
        start = end


def show_term(term, spotlight=False):
    if term not in BitcoinTerminology:
        return
    state["term"] = term
    state["recent"] = [term] + [t for t in state["recent"] if t != term][:7]
    short, full = term_category(term)
    chip_var.set(("SPOTLIGHT  ·  " if spotlight else "") + short.upper())
    category_var.set(full)
    title_var.set(term)
    source = term_source(term) or {}

    body.config(state="normal")
    body.delete("1.0", tk.END)
    body.insert("1.0", BitcoinTerminology[term], ("body",))
    if source.get("why_it_matters"):
        body.insert(tk.END, "\n\nWHY IT MATTERS\n", ("label",))
        body.insert(tk.END, source["why_it_matters"], ("body",))
    highlight_query()
    body.config(state="disabled")
    body.yview_moveto(0)

    state["url"] = source.get("source_url")
    if state["url"]:
        source_title_var.set(source.get("source_title") or state["url"])
        source_row.grid()
        open_button.grid()
    else:
        source_row.grid_remove()
        open_button.grid_remove()
    render_media(term)
    card_canvas.yview_moveto(0)
    root.after_idle(fit_body)


def fit_body(_event=None):
    """Size the definition box to the exact pixel height of its full text."""
    if body.winfo_width() < 120:  # not laid out yet; wrapping would be meaningless
        root.after(50, fit_body)
        return
    try:
        counted = body.count("1.0", "end", "update", "ypixels")
    except tk.TclError:
        return
    if isinstance(counted, tuple):
        counted = counted[0]
    height = min(int(counted or 0) + 2 * int(body.cget("pady")) + 4, 20000)
    if body_frame.winfo_reqheight() != height:
        body_frame.config(height=height)


def show_spotlight():
    """Open a random term in full on launch, preferring one with a picture."""
    pictured = [t for t in ALL_TERMS if "image" in MEDIA.get(t, {})]
    pool = pictured if pictured and random.random() < 0.8 else ALL_TERMS
    show_term(random.choice(pool), spotlight=True)


# -- media rendering ------------------------------------------------------------
def _make_photo(data, max_w, max_h):
    """PhotoImage scaled to fit; JPEG/WebP need Pillow, PNG/GIF work natively."""
    if _PILImage is not None:
        image = _PILImage.open(io.BytesIO(data))
        image.load()
        if image.mode not in ("RGB", "RGBA"):
            image = image.convert("RGBA")
        image.thumbnail((max_w, max_h))
        return _PILImageTk.PhotoImage(image)
    if data[:8] == b"\x89PNG\r\n\x1a\n" or data[:6] in (b"GIF87a", b"GIF89a"):
        photo = tk.PhotoImage(data=base64.b64encode(data))
        factor = max(1, math.ceil(max(photo.width() / max_w, photo.height() / max_h)))
        return photo.subsample(factor) if factor > 1 else photo
    return None


def load_image_async(url, max_w, max_h, on_done):
    """Fetch in a worker thread; build the image on the Tk thread via a queue."""
    token = state["media_token"]

    def work():
        try:
            data = _cached_fetch(url)
        except Exception:
            data = None
        _media_results.put((token, data, max_w, max_h, on_done))

    threading.Thread(target=work, daemon=True).start()


def _drain_media():
    while True:
        try:
            token, data, max_w, max_h, on_done = _media_results.get_nowait()
        except queue.Empty:
            break
        if token != state["media_token"]:
            continue
        photo = None
        if data:
            try:
                photo = _make_photo(data, max_w, max_h)
            except Exception:
                photo = None
        if photo is not None:
            _media_refs.append(photo)
        on_done(photo, data is not None)
    root.after(60, _drain_media)


def _clickable(widgets, url, hover_target=None):
    for widget in widgets:
        widget.configure(cursor="hand2")
        widget.bind("<Button-1>", lambda _e, u=url: webbrowser.open(u))
    if hover_target is not None:
        for widget in widgets:
            widget.bind("<Enter>", lambda _e: hover_target.config(highlightbackground=GREEN), add="+")
            widget.bind("<Leave>", lambda _e: hover_target.config(highlightbackground=BORDER), add="+")


def _image_panel(parent, term, image):
    box = tk.Frame(parent, bg=SURFACE, highlightthickness=1, highlightbackground=BORDER)
    pic = tk.Label(box, bg=SURFACE, fg=FAINT, text="Loading picture…", font=(SANS, 9),
                   width=38, height=10, justify="center")
    pic.pack(padx=8, pady=(8, 6))
    is_video = image.get("kind") == "video"
    caption = tk.Label(box, bg=SURFACE, fg=LINK, font=(SANS, 9, "underline"), anchor="w",
                       text=("▶ Video  ·  " if is_video else "") + "Wikipedia: " + image["article_title"])
    caption.pack(fill="x", padx=10)
    credit = tk.Label(box, bg=SURFACE, fg=FAINT, font=(SANS, 8), anchor="w", justify="left",
                      wraplength=300, text=f"{image['artist']}  ·  {image['license']}  ·  Wikimedia Commons")
    credit.pack(fill="x", padx=10, pady=(1, 8))
    _clickable([pic, credit], image["file_page"], box)
    _clickable([caption], image["article"], box)

    def done(photo, fetched):
        if not pic.winfo_exists():
            return
        root.after_idle(fit_body)
        if photo is not None:
            pic.config(image=photo, text="", width=photo.width(), height=photo.height())
        elif fetched and _PILImage is None:
            pic.config(text="Photo preview needs Pillow\n(pip install pillow)\n\nClick to open the picture")
        else:
            pic.config(text="Picture unavailable offline\n\nClick to open it online")

    load_image_async(image["url"], 320, 190, done)
    return box


def _video_tile(parent, video):
    url = "https://www.youtube.com/watch?v=" + video["id"]
    tile = tk.Frame(parent, bg=SURFACE, highlightthickness=1, highlightbackground=BORDER)
    thumb = tk.Canvas(tile, width=112, height=63, bg=RAISED, highlightthickness=0)
    thumb.grid(row=0, column=0, rowspan=2, padx=6, pady=6)

    def play_badge():
        thumb.create_oval(42, 17, 70, 45, fill=BG, outline=GREEN, width=1.5)
        thumb.create_polygon(52, 24, 52, 38, 63, 31, fill=GREEN, outline="")

    play_badge()
    title = tk.Label(tile, text=video["title"], bg=SURFACE, fg=TEXT, font=(SANS, 9, "bold"),
                     anchor="w", justify="left", wraplength=250)
    _wrapping_labels.append((title, 150))
    title.grid(row=0, column=1, sticky="sw", padx=(2, 8), pady=(6, 0))
    meta = tk.Label(tile, text=f"▶ YouTube  ·  {video['channel']}", bg=SURFACE, fg=MUTED,
                    font=(SANS, 8), anchor="w")
    meta.grid(row=1, column=1, sticky="nw", padx=(2, 8), pady=(0, 6))
    tile.grid_columnconfigure(1, weight=1)
    _clickable([tile, thumb, title, meta], url, tile)

    def done(photo, _fetched):
        if photo is not None and thumb.winfo_exists():
            thumb.delete("all")
            thumb.create_image(56, 31, image=photo)
            play_badge()

    load_image_async(f"https://i.ytimg.com/vi/{video['id']}/mqdefault.jpg", 112, 63, done)
    return tile


def render_media(term):
    state["media_token"] += 1
    _media_refs.clear()
    for child in media_row.winfo_children():
        child.destroy()
    entry = MEDIA.get(term, {})
    image, videos = entry.get("image"), entry.get("videos", [])[:3]
    column = 0
    if image:
        _image_panel(media_row, term, image).grid(row=0, column=0, sticky="nw", padx=(0, 14))
        column = 1
    _wrapping_labels.clear()
    side = tk.Frame(media_row, bg=CARD)
    side.bind("<Configure>", lambda e: [label.config(wraplength=max(140, e.width - margin))
                                        for label, margin in _wrapping_labels
                                        if label.winfo_exists()])
    side.grid(row=0, column=column, sticky="nsew")
    side.grid_columnconfigure(0, weight=1)
    media_row.grid_columnconfigure(0, weight=0 if image else 1)
    media_row.grid_columnconfigure(1, weight=1 if image else 0)
    if videos:
        tk.Label(side, text="VIDEOS FROM THE SOURCE LESSON", bg=CARD, fg=MUTED,
                 font=(MONO, 8, "bold")).grid(row=0, column=0, sticky="w", pady=(0, 6))
        for row, video in enumerate(videos, start=1):
            _video_tile(side, video).grid(row=row, column=0, sticky="ew", pady=(0, 6))
    else:
        tk.Label(side, text="WATCH & EXPLORE", bg=CARD, fg=MUTED, font=(MONO, 8, "bold")).grid(
            row=0, column=0, sticky="w", pady=(0, 6))
        hint = tk.Label(side, text=("No matched lesson video yet — search for explainers:" if image
                                    else "No matched picture or lesson video yet — explore online:"),
                        bg=CARD, fg=FAINT, font=(SANS, 9), anchor="w", justify="left", wraplength=260)
        hint.grid(row=1, column=0, sticky="w", pady=(0, 8))
        _wrapping_labels.append((hint, 10))
    links = tk.Frame(side, bg=CARD)
    links.grid(row=9, column=0, sticky="w", pady=(4, 0))
    FlatButton(links, "▶  Find videos", lambda: webbrowser.open(youtube_search_url(term)),
               primary=not videos).grid(row=0, column=0, padx=(0, 6))
    FlatButton(links, "Find images", lambda: webbrowser.open(commons_search_url(term))).grid(
        row=0, column=1)


def copy_current():
    term = state["term"]
    if not term:
        return
    root.clipboard_clear()
    root.clipboard_append(f"{term}\n\n{BitcoinTerminology[term]}")
    toast("Copied to clipboard")


def open_source():
    if state["url"]:
        webbrowser.open(state["url"])


def random_term(_event=None):
    term = random.choice(ALL_TERMS)
    entry_var.set(term)
    show_term(term)
    return "break"


def toast(message):
    toast_var.set(message)
    toast_label.place(relx=0.5, rely=1.0, y=-44, anchor="s")
    root.after(1400, toast_label.place_forget)


def clear_search(_event=None):
    entry_var.set("")
    entry.focus_set()
    return "break"


# -----------------------------------------------------------------------------
# LAYOUT
# -----------------------------------------------------------------------------
shell = tk.Frame(root, bg=BG, padx=26, pady=20)
shell.pack(fill=tk.BOTH, expand=True)
shell.grid_columnconfigure(1, weight=1)
shell.grid_rowconfigure(2, weight=1)

# Header ----------------------------------------------------------------------
header = tk.Frame(shell, bg=BG)
header.grid(row=0, column=0, columnspan=2, sticky="ew")
header.grid_columnconfigure(1, weight=1)

# Pixel-art "L" in the BitcoinVersus.tech style (packaging/make_logo.py draws it).
_mark_image = None
for _mark_file in (_here / "lexicon_mark.png", _here / "packaging" / "lexicon_mark.png"):
    if _mark_file.is_file():
        try:
            _mark_image = tk.PhotoImage(file=str(_mark_file))
        except tk.TclError:
            _mark_image = None
        break
if _mark_image is not None:
    mark = tk.Label(header, image=_mark_image, bg=BG, bd=0, highlightthickness=0)
else:
    mark = tk.Canvas(header, width=38, height=38, bg=BG, highlightthickness=0)
    round_rect(mark, 1, 1, 37, 37, 10, fill=GREEN_SOFT, outline=GREEN, width=1.5)
    mark.create_text(19, 19, text="L", fill=GREEN, font=(MONO, 17, "bold"))
mark.grid(row=0, column=0, rowspan=2, padx=(0, 14))

tk.Label(header, text="THE LEXICON", bg=BG, fg=TEXT, font=(SANS, 19, "bold")).grid(
    row=0, column=1, sticky="w")
tk.Label(header, text="Bitcoin mining & engineering reference", bg=BG, fg=MUTED,
         font=(SANS, 9)).grid(row=1, column=1, sticky="w")

chips = tk.Frame(header, bg=BG)
chips.grid(row=0, column=2, rowspan=2, sticky="e")
for text, fg in ((f"{len(ALL_TERMS):,} TERMS", GREEN), ("v70", MUTED)):
    tk.Label(chips, text=text, bg=SURFACE, fg=fg, font=(MONO, 9, "bold"), padx=10, pady=4,
             highlightthickness=1, highlightbackground=BORDER).pack(side=tk.LEFT, padx=(8, 0))

# Neon rule with a fade
rule = tk.Canvas(shell, height=2, bg=BG, highlightthickness=0)
rule.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(14, 16))


def _draw_rule(event):
    rule.delete("all")
    steps = 48
    for i in range(steps):
        t = i / steps
        g = int(0xff * (1 - t) + 0x0a * t)
        color = f"#{int(0x39 * (1 - t) + 0x07 * t):02x}{g:02x}{int(0x14 * (1 - t) + 0x0a * t):02x}"
        rule.create_rectangle(event.width * t, 0, event.width * (t + 1 / steps) + 1, 2,
                              fill=color, outline="")


rule.bind("<Configure>", _draw_rule)

# Left column: search + results ---------------------------------------------------
left = tk.Frame(shell, bg=BG, width=380)
left.grid(row=2, column=0, sticky="nsw", padx=(0, 18))
left.grid_propagate(False)
left.grid_columnconfigure(0, weight=1)
left.grid_rowconfigure(2, weight=1)

search_panel = RoundedPanel(left, fill=RAISED, outline=BORDER, radius=14, pad=8, height=54)
search_panel.grid(row=0, column=0, sticky="ew")
sp = search_panel.inner
sp.grid_columnconfigure(1, weight=1)
tk.Label(sp, text="⌕", bg=RAISED, fg=GREEN, font=(SANS, 16)).grid(row=0, column=0, padx=(6, 6))
entry = tk.Entry(sp, textvariable=entry_var, bg=RAISED, fg=TEXT, insertbackground=GREEN,
                 relief="flat", bd=0, highlightthickness=0, font=(SANS, 14),
                 selectbackground=GREEN_SOFT, selectforeground=GREEN)
entry.grid(row=0, column=1, sticky="ew", ipady=6)
clear_button = tk.Label(sp, text="✕", bg=RAISED, fg=MUTED, font=(SANS, 11), cursor="hand2",
                        padx=8)
clear_button.grid(row=0, column=2)
clear_button.bind("<Button-1>", clear_search)
entry.bind("<FocusIn>", lambda _e: search_panel.set_outline(GREEN))
entry.bind("<FocusOut>", lambda _e: search_panel.set_outline(BORDER))

list_header = tk.Frame(left, bg=BG)
list_header.grid(row=1, column=0, sticky="ew", pady=(14, 6))
list_header.grid_columnconfigure(0, weight=1)
tk.Label(list_header, textvariable=list_title_var, bg=BG, fg=MUTED,
         font=(MONO, 9, "bold")).grid(row=0, column=0, sticky="w", padx=(4, 0))
tk.Label(list_header, textvariable=status_var, bg=BG, fg=FAINT, font=(SANS, 9)).grid(
    row=0, column=1, sticky="e")
shuffle = tk.Label(list_header, text="↻", bg=BG, fg=GREEN, font=(SANS, 12, "bold"),
                   cursor="hand2", padx=6)
shuffle.grid(row=0, column=2, sticky="e")
shuffle.bind("<Button-1>", lambda _e: (entry_var.set(""), explore()))

list_panel = RoundedPanel(left, fill=CARD, outline=BORDER, radius=16, pad=6)
list_panel.grid(row=2, column=0, sticky="nsew")
list_panel.inner.grid_columnconfigure(0, weight=1)
list_panel.inner.grid_rowconfigure(0, weight=1)
results = ResultList(list_panel.inner, show_term)
results.canvas.grid(row=0, column=0, sticky="nsew")

# Right column: reading card ------------------------------------------------------
card_panel = RoundedPanel(shell, fill=CARD, outline=BORDER, radius=20, pad=26)
card_panel.grid(row=2, column=1, sticky="nsew")
card = card_panel.inner
card.grid_columnconfigure(0, weight=1)
card.grid_rowconfigure(0, weight=1)

# The whole card scrolls, so a definition is always written out in full with
# its picture and videos underneath (no clipped text box).
card_canvas = tk.Canvas(card, bg=CARD, highlightthickness=0, bd=0)
card_canvas.grid(row=0, column=0, sticky="nsew")
card_scroll = ttk.Scrollbar(card, orient=tk.VERTICAL, style="Lexicon.Vertical.TScrollbar",
                            command=card_canvas.yview)
card_scroll.grid(row=0, column=1, sticky="ns", padx=(8, 0))


def _card_scrollset(first, last):
    if float(first) <= 0.0 and float(last) >= 1.0:
        card_scroll.grid_remove()
    else:
        card_scroll.grid()
    card_scroll.set(first, last)


card_canvas.configure(yscrollcommand=_card_scrollset)
card_content = tk.Frame(card_canvas, bg=CARD)
card_content.grid_columnconfigure(0, weight=1)
_card_window = card_canvas.create_window(0, 0, window=card_content, anchor="nw")
card_canvas.bind("<Configure>", lambda e: card_canvas.itemconfigure(_card_window, width=e.width))
card_content.bind("<Configure>", lambda _e: card_canvas.configure(
    scrollregion=(0, 0, card_content.winfo_reqwidth(), card_content.winfo_reqheight())))

top_row = tk.Frame(card_content, bg=CARD)
top_row.grid(row=0, column=0, sticky="ew")
top_row.grid_columnconfigure(1, weight=1)
tk.Label(top_row, textvariable=chip_var, bg=GREEN_SOFT, fg=GREEN, font=(MONO, 8, "bold"),
         padx=10, pady=3).grid(row=0, column=0, sticky="w")
actions = tk.Frame(top_row, bg=CARD)
actions.grid(row=0, column=2, sticky="e")
open_button = FlatButton(actions, "Open source ↗", open_source)
open_button.grid(row=0, column=0, padx=(0, 6))
FlatButton(actions, "Copy", copy_current).grid(row=0, column=1, padx=(0, 6))
FlatButton(actions, "Random", random_term, primary=True).grid(row=0, column=2)

title_label = tk.Label(card_content, textvariable=title_var, bg=CARD, fg=TEXT,
                       font=(SANS, 24, "bold"), anchor="w", justify="left")
title_label.grid(row=1, column=0, sticky="ew", pady=(16, 2))
tk.Label(card_content, textvariable=category_var, bg=CARD, fg=MUTED, font=(SANS, 10),
         anchor="w").grid(row=2, column=0, sticky="new", pady=(0, 14))

body_frame = tk.Frame(card_content, bg=CARD)
body_frame.grid(row=3, column=0, sticky="new")
body_frame.grid_propagate(False)  # height set in pixels by fit_body()
body_frame.grid_columnconfigure(0, weight=1)
body_frame.grid_rowconfigure(0, weight=1)
body_scroll = ttk.Scrollbar(body_frame, orient=tk.VERTICAL, style="Lexicon.Vertical.TScrollbar")
body = tk.Text(body_frame, wrap=tk.WORD, bg=CARD, fg=TEXT, relief="flat", bd=0, height=6,
               highlightthickness=0, font=(SANS, 13), padx=2, pady=4, spacing1=3, spacing2=5,
               spacing3=6, insertbackground=GREEN, selectbackground=GREEN_SOFT,
               selectforeground=GREEN, cursor="arrow")
body.grid(row=0, column=0, sticky="nsew")
body_scroll.grid(row=0, column=1, sticky="ns", padx=(8, 0))
body_scroll.config(command=body.yview)


def _autohide_scroll(first, last):
    """Show the scrollbar only when the definition is taller than the card."""
    if float(first) <= 0.0 and float(last) >= 1.0:
        body_scroll.grid_remove()
    else:
        body_scroll.grid()
    body_scroll.set(first, last)


body.config(yscrollcommand=_autohide_scroll)
body.bind("<MouseWheel>", lambda e: (_route_wheel(e), "break")[1])
body.tag_configure("body", foreground=TEXT)
body.tag_configure("label", foreground=GREEN, font=(MONO, 9, "bold"), spacing1=10)
body.tag_configure("match", background=GREEN_SOFT, foreground=GREEN)
body.config(state="disabled")

media_row = tk.Frame(card_content, bg=CARD)
media_row.grid(row=4, column=0, sticky="ew", pady=(14, 0))

source_row = tk.Frame(card_content, bg=SURFACE, highlightthickness=1, highlightbackground=BORDER)
source_row.grid(row=5, column=0, sticky="ew", pady=(14, 0))
source_row.grid_columnconfigure(1, weight=1)
tk.Label(source_row, text="SOURCE", bg=SURFACE, fg=MUTED, font=(MONO, 8, "bold"), padx=12,
         pady=10).grid(row=0, column=0, sticky="w")
source_link = tk.Label(source_row, textvariable=source_title_var, bg=SURFACE, fg=LINK,
                       font=(SANS, 10, "underline"), anchor="w", justify="left", cursor="hand2")
source_link.grid(row=0, column=1, sticky="ew", padx=(0, 12), pady=8)
source_link.bind("<Button-1>", lambda _e: open_source())
source_row.bind("<Configure>", lambda e: source_link.config(wraplength=max(160, e.width - 110)))

# Footer: keyboard hints as key caps ------------------------------------------------
footer = tk.Frame(shell, bg=BG)
footer.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(14, 0))
for key, action in (("Enter", "open"), ("↑ ↓", "browse"), ("Ctrl+L", "search"),
                    ("Ctrl+R", "random"), ("Ctrl+Shift+C", "copy"), ("Esc", "clear"),
                    ("Ctrl+Q", "quit")):
    tk.Label(footer, text=key, bg=SURFACE, fg=TEXT, font=(MONO, 8), padx=6, pady=1,
             highlightthickness=1, highlightbackground=BORDER).pack(side=tk.LEFT)
    tk.Label(footer, text=action, bg=BG, fg=FAINT, font=(SANS, 9)).pack(side=tk.LEFT,
                                                                       padx=(5, 14))
tk.Label(footer, text="BitcoinVersus.Tech", bg=BG, fg=GREEN_DIM, font=(MONO, 9, "bold"),
         cursor="hand2").pack(side=tk.RIGHT)
footer.winfo_children()[-1].bind("<Button-1>",
                                 lambda _e: webbrowser.open("https://bitcoinversus.tech/"))

toast_var = tk.StringVar()
toast_label = tk.Label(root, textvariable=toast_var, bg=GREEN, fg=BG, font=(SANS, 10, "bold"),
                       padx=14, pady=6)


# -----------------------------------------------------------------------------
# KEY BINDINGS
# -----------------------------------------------------------------------------
def on_enter(_event=None):
    if results.items:
        results.select(results.index if results.index >= 0 else 0)
    return "break"


def focus_results(_event=None):
    results.focus()
    return "break"


entry.bind("<Return>", on_enter)
entry.bind("<Down>", focus_results)
entry.bind("<Escape>", clear_search)
results.canvas.bind("<Escape>", lambda _e: (entry.focus_set(), "break")[1])
root.bind("<Control-l>", lambda _e: (entry.focus_set(), entry.select_range(0, tk.END), "break")[2])
root.bind("<Control-r>", random_term)
root.bind("<Control-C>", lambda _e: (copy_current(), "break")[1])
root.bind("<Control-q>", lambda _e: root.destroy())
entry_var.trace_add("write", update_suggestions)

def _route_wheel(event):
    """Scroll whatever is under the pointer (Windows sends wheel events to focus)."""
    widget = root.winfo_containing(event.x_root, event.y_root)
    steps = -1 if (getattr(event, "delta", 0) > 0 or getattr(event, "num", 0) == 4) else 1
    if widget is results.canvas:
        results.canvas.yview_scroll(steps * 2, "units")
        return
    while widget is not None:
        if widget is card_canvas:
            card_canvas.yview_scroll(steps, "units")
            return
        widget = getattr(widget, "master", None)


root.bind_all("<MouseWheel>", _route_wheel)
root.bind_all("<Button-4>", _route_wheel)  # X11 wheel up
root.bind_all("<Button-5>", _route_wheel)  # X11 wheel down
card_content.bind("<Configure>", lambda e: (title_label.config(wraplength=max(200, e.width - 10)),
                                            root.after_idle(fit_body)), add="+")
card_canvas.configure(yscrollincrement=24)
update_suggestions()
show_spotlight()
root.after(60, _drain_media)
entry.focus_set()

_argv = __import__("sys").argv
if __name__ == "__main__" and "--gui-smoke" in _argv:
    # Exercise the UI once without user input, then exit (CI check under Xvfb,
    # and on Windows against the packaged Lexicon.exe, which has no console:
    # set LEXICON_SMOKE_OUT to get the result in a file).
    import os as _os
    import time as _time
    import traceback as _traceback

    def _smoke_report(text):
        print(text)
        out = _os.environ.get("LEXICON_SMOKE_OUT")
        if out:
            Path(out).write_text(text + "\n", encoding="utf-8")

    try:
        root.update()
        entry_var.set("hash")
        root.update()
        on_enter()
        root.update()
        assert state["term"], "search did not open a definition"
        entry_var.set("")
        random_term()
        root.update()
        show_term("fusion splicer")
        root.update()
        assert media_row.winfo_children(), "media strip missing"
        entry_var.set("thermodynamics")
        root.update()
        found = {term for term, _aliases in SEARCH_INDEX if "thermodynamics" in term.lower()}
        for law in ("zeroth", "first", "second", "third"):
            assert f"{law} law of thermodynamics" in found, f"{law} law missing"
        show_term("second law of thermodynamics")
        root.update()
        assert "WHY IT MATTERS" in body.get("1.0", "end"), "why-it-matters note missing"
        entry_var.set("")
        root.update()
        pictures = "not checked"
        if _os.environ.get("LEXICON_REQUIRE_PICTURES"):
            assert _PILImage is not None, "Pillow is missing from this build"
            deadline = _time.time() + 40
            while not _media_refs and _time.time() < deadline:
                root.update()
                _time.sleep(0.05)
            assert _media_refs, "no picture or thumbnail loaded within 40 s"
            pictures = f"{len(_media_refs)} loaded"
        longest = max(ALL_TERMS, key=lambda t: len(BitcoinTerminology[t]))
        show_term(longest)
        root.update()
        fit_body()
        root.update()
        top, bottom = body.yview()
        assert top <= 0.0 and bottom >= 1.0, f"definition clipped: {body.yview()}"
        copy_current()
        root.update()
        _smoke_report("Lexicon70 GUI smoke: search, open, random, media, copy, thermodynamics OK"
                      f" (pictures: {pictures})")
        root.destroy()
    except BaseException:
        _smoke_report("Lexicon70 GUI smoke FAILED\n" + _traceback.format_exc())
        _os._exit(1)
elif __name__ == "__main__" and "--gui-demo" in _argv:
    # Scripted tour for screenshots: spotlight (0-4 s), search + result (4-8 s),
    # term with picture and lesson videos (8-12 s), then exit.
    random.seed(69)
    show_spotlight()

    def _demo_search():
        entry_var.set("thermodynamics")
        results.select(0)

    def _demo_sourced():
        entry_var.set("second law of thermodynamics")
        results.select(0)

    root.after(5000, _demo_search)
    root.after(9000, _demo_sourced)
    root.after(13500, root.destroy)
    root.mainloop()
else:
    root.mainloop()
