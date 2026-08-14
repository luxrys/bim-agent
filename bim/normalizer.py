from bim.properties import get_property_value


def parse_size(value):
    """
    Parse BIM dimension strings.

    Examples:

        0,88x2,01
        0.88x2.01
        0,88 X 2,01

    Returns:

        (width, height)

    Unit:
        meter
    """

    if value is None:
        return None

    if not isinstance(value, str):
        return None

    try:

        value = value.strip()

        value = value.replace(
            ",",
            "."
        )

        value = value.lower()

        value = value.replace(
            " ",
            ""
        )

        parts = value.split("x")

        if len(parts) < 2:
            return None

        width = float(parts[0])
        height = float(parts[1])

        return width, height

    except (
        ValueError,
        TypeError
    ):
        return None


def normalize_door(door):
    """
    Convert raw IFC door data into
    a normalized BIM representation.
    """

    opening_size = parse_size(
        get_property_value(
            door,
            "Größe Ausgang"
        )
    )

    wall_opening_size = parse_size(
        get_property_value(
            door,
            "Größe Wandloch"
        )
    )

    input_opening_size = parse_size(
        get_property_value(
            door,
            "Größe laut Eingabe"
        )
    )

    return {

        "id": door.GlobalId,

        "name": door.Name
        or "Unnamed Door",

        "type": door.is_a(),

        "opening_size":
            opening_size,

        "opening_width":
            (
                opening_size[0]
                if opening_size
                else None
            ),

        "opening_height":
            (
                opening_size[1]
                if opening_size
                else None
            ),

        "wall_opening_size":
            wall_opening_size,

        "input_opening_size":
            input_opening_size,

        "from_room":
            get_property_value(
                door,
                "Von Raum"
            ),

        "to_room":
            get_property_value(
                door,
                "zu Raum"
            ),

        "floor":
            get_property_value(
                door,
                "Ursprungsgeschoss"
            ),

        "room_name":
            get_property_value(
                door,
                "Raumname"
            ),

        "room_number":
            get_property_value(
                door,
                "Raumnummer"
            ),
    }


def normalize_all_doors(parser):

    doors = parser.get_doors()

    return [
        normalize_door(door)
        for door in doors
    ]



def parse_size(value):
    """
    Parse BIM dimension strings.

    Examples:

        0,88x2,01
        0.88x2.01
        0,88 X 2,01
        0,88x2,01x0,24

    Returns:

        (width, height)

    Unit:
        meter
    """

    if value is None:
        return None

    # IFC may return wrapped values
    if hasattr(
        value,
        "wrappedValue"
    ):
        value = value.wrappedValue

    if not isinstance(
        value,
        str
    ):
        return None

    try:

        value = value.strip()

        value = value.replace(
            ",",
            "."
        )

        value = value.lower()

        value = value.replace(
            " ",
            ""
        )

        parts = value.split("x")

        if len(parts) < 2:
            return None

        width = float(
            parts[0]
        )

        height = float(
            parts[1]
        )

        return (
            width,
            height
        )

    except (
        ValueError,
        TypeError
    ):

        return None