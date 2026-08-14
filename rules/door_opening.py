DIMENSION_TOLERANCE_M = 0.001


def check_door_opening_consistency(door):
    """
    Compare:

        Größe Wandloch

    with:

        Größe laut Eingabe

    Missing BIM data is reported as UNKNOWN
    instead of causing a calculation error.
    """

    wall_opening = door.get(
        "wall_opening_size"
    )

    input_opening = door.get(
        "input_opening_size"
    )

    # --------------------------------------------------
    # Missing data
    # --------------------------------------------------

    if wall_opening is None:

        return {

            "rule":
                "Door Opening Consistency",

            "rule_id":
                "door_opening_consistency",

            "status":
                "UNKNOWN",

            "element_id":
                door.get("id"),

            "element_name":
                door.get("name"),

            "wall_opening":
                None,

            "input_opening":
                input_opening,

            "message":
                "Größe Wandloch is missing."
        }

    if input_opening is None:

        return {

            "rule":
                "Door Opening Consistency",

            "rule_id":
                "door_opening_consistency",

            "status":
                "UNKNOWN",

            "element_id":
                door.get("id"),

            "element_name":
                door.get("name"),

            "wall_opening":
                wall_opening,

            "input_opening":
                None,

            "message":
                "Größe laut Eingabe is missing."
        }

    # --------------------------------------------------
    # Validate dimensions
    # --------------------------------------------------

    if len(wall_opening) < 2:

        return {

            "rule":
                "Door Opening Consistency",

            "rule_id":
                "door_opening_consistency",

            "status":
                "UNKNOWN",

            "element_id":
                door.get("id"),

            "element_name":
                door.get("name"),

            "message":
                "Invalid wall opening dimensions."
        }

    if len(input_opening) < 2:

        return {

            "rule":
                "Door Opening Consistency",

            "rule_id":
                "door_opening_consistency",

            "status":
                "UNKNOWN",

            "element_id":
                door.get("id"),

            "element_name":
                door.get("name"),

            "message":
                "Invalid input opening dimensions."
        }

    # --------------------------------------------------
    # Actual comparison
    # --------------------------------------------------

    wall_width = wall_opening[0]

    wall_height = wall_opening[1]

    input_width = input_opening[0]

    input_height = input_opening[1]

    width_difference = abs(
        wall_width - input_width
    )

    height_difference = abs(
        wall_height - input_height
    )

    tolerance = (
        DIMENSION_TOLERANCE_M
    )

    is_consistent = (

        width_difference <= tolerance

        and

        height_difference <= tolerance
    )

    # --------------------------------------------------
    # PASS
    # --------------------------------------------------

    if is_consistent:

        return {

            "rule":
                "Door Opening Consistency",

            "rule_id":
                "door_opening_consistency",

            "status":
                "PASS",

            "element_id":
                door.get("id"),

            "element_name":
                door.get("name"),

            "wall_opening":
                [
                    wall_width,
                    wall_height
                ],

            "input_opening":
                [
                    input_width,
                    input_height
                ],

            "width_difference_mm":
                round(
                    width_difference * 1000,
                    1
                ),

            "height_difference_mm":
                round(
                    height_difference * 1000,
                    1
                ),

            "message":
                "Wall opening size is consistent "
                "with the input opening size."
        }

    # --------------------------------------------------
    # FAIL
    # --------------------------------------------------

    return {

        "rule":
            "Door Opening Consistency",

        "rule_id":
            "door_opening_consistency",

        "status":
            "FAIL",

        "element_id":
            door.get("id"),

        "element_name":
            door.get("name"),

        "wall_opening":
            [
                wall_width,
                wall_height
            ],

        "input_opening":
            [
                input_width,
                input_height
            ],

        "width_difference_mm":
            round(
                width_difference * 1000,
                1
            ),

        "height_difference_mm":
            round(
                height_difference * 1000,
                1
            ),

        "message":
            "Wall opening size is inconsistent "
            "with the input opening size."
    }