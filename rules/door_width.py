MIN_DOOR_WIDTH_M = 0.90


def check_door_width(door):
    """
    Rule:
        Door clear opening width >= 900 mm

    IMPORTANT:
        900 mm is a configurable demo threshold.
        It should not be presented as a universal
        building-code requirement.
    """

    width = door.get(
        "opening_width"
    )

    if width is None:

        return {

            "rule":
                "Door Width Check",

            "rule_id":
                "door_width",

            "status":
                "UNKNOWN",

            "element_id":
                door.get("id"),

            "element_name":
                door.get("name"),

            "actual_width_mm":
                None,

            "required_width_mm":
                900,

            "message":
                "Door opening width is missing."
        }

    actual_width_mm = (
        width * 1000
    )

    required_width_mm = (
        MIN_DOOR_WIDTH_M * 1000
    )

    if width >= MIN_DOOR_WIDTH_M:

        return {

            "rule":
                "Door Width Check",

            "rule_id":
                "door_width",

            "status":
                "PASS",

            "element_id":
                door.get("id"),

            "element_name":
                door.get("name"),

            "actual_width_mm":
                round(
                    actual_width_mm,
                    1
                ),

            "required_width_mm":
                round(
                    required_width_mm,
                    1
                ),

            "difference_mm":
                round(
                    actual_width_mm
                    - required_width_mm,
                    1
                ),

            "message":
                "Door opening width satisfies "
                "the configured threshold."
        }

    return {

        "rule":
            "Door Width Check",

        "rule_id":
            "door_width",

        "status":
            "FAIL",

        "element_id":
            door.get("id"),

        "element_name":
            door.get("name"),

        "actual_width_mm":
            round(
                actual_width_mm,
                1
            ),

        "required_width_mm":
            round(
                required_width_mm,
                1
            ),

        "difference_mm":
            round(
                actual_width_mm
                - required_width_mm,
                1
            ),

        "message":
            "Door opening width is below "
            "the configured threshold."
    }