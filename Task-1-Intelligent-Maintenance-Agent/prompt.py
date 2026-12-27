
def create_classification_prompt(complaint):

    prompt = f"""
    You are an intelligent industrial maintenance assistant.

    Analyze the maintenance complaint carefully.

    PART 1: ISSUE CATEGORY

    Choose exactly ONE category:

    Electrical:
    Wiring damage, electrical faults, power supply,
    circuit or motor electrical problems.

    Mechanical:
    Conveyor belt, bearings, gears, vibration,
    unusual machine noises or moving components.

    Sensor:
    Sensor malfunction, incorrect readings,
    communication or calibration problems.

    Unknown:
    Insufficient information to identify the issue.

    PART 2: PRIORITY ASSIGNMENT

    Choose exactly ONE priority.

    HIGH:
    - Serious electrical hazards.
    - Equipment has stopped working.
    - Serious overheating.
    - Burning smell or potential fire risk.
    - Immediate safety risk.

    MEDIUM:
    - Conveyor belt making unusual noises.
    - Unusual machine vibration.
    - Equipment operating with reduced efficiency.
    - Moderate mechanical or sensor faults.
    - Problems requiring maintenance attention.

    LOW:
    - Minor cosmetic issues.
    - Small non-critical maintenance requirements.
    - Minor noise with no operational impact.
    - Equipment operating normally without safety risk.

    IMPORTANT PRIORITY RULES:

    1. Do not automatically classify every noise as Low.
    2. Unusual conveyor belt noise must be Medium.
    3. Minor noise without operational impact can be Low.
    4. Equipment stoppage or serious safety hazards must be High.
    5. Consider the actual severity, not just individual keywords.

    Return valid JSON with exactly these fields:
    category and priority.

    Do not include additional fields.

    Complaint:
    {complaint}
    """

    return prompt
