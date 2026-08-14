import os
import json

from bim.parser import IFCParser
from bim.properties import get_all_properties
from bim.normalizer import normalize_all_doors


# ============================================================
# Configuration
# ============================================================

IFC_FILE = "data/model.ifc"


# ============================================================
# Helper Functions
# ============================================================

def print_separator(title=None):
    """
    Print a visual separator.
    """

    print()
    print("=" * 80)

    if title:
        print(title)

    print("=" * 80)


def print_door_properties(door, index):
    """
    Print important properties of one normalized door.
    """

    print()
    print(f"Door #{index}")
    print("-" * 80)

    print(
        f"ID: {door.get('id')}"
    )

    print(
        f"Name: {door.get('name')}"
    )

    print(
        f"Type: {door.get('type')}"
    )

    print(
        f"Opening width: "
        f"{door.get('opening_width')}"
    )

    print(
        f"Opening height: "
        f"{door.get('opening_height')}"
    )

    print(
        f"Opening size: "
        f"{door.get('opening_size')}"
    )

    print(
        f"Wall opening size: "
        f"{door.get('wall_opening_size')}"
    )

    print(
        f"Input opening size: "
        f"{door.get('input_opening_size')}"
    )

    print(
        f"From room: "
        f"{door.get('from_room')}"
    )

    print(
        f"To room: "
        f"{door.get('to_room')}"
    )

    print(
        f"Floor: "
        f"{door.get('floor')}"
    )

    print(
        f"Room name: "
        f"{door.get('room_name')}"
    )

    print(
        f"Room number: "
        f"{door.get('room_number')}"
    )


def check_required_properties(
    normalized_doors
):
    """
    Check whether the properties required by
    our BIM rules are available.
    """

    print_separator(
        "REQUIRED PROPERTY CHECK"
    )

    required_properties = [
        "opening_width",
        "wall_opening_size",
        "input_opening_size",
    ]

    for door in normalized_doors:

        print()
        print(
            f"{door.get('name')} "
            f"({door.get('id')})"
        )

        for prop in required_properties:

            value = door.get(
                prop
            )

            if value is None:

                print(
                    f"  ❌ {prop}: MISSING"
                )

            else:

                print(
                    f"  ✅ {prop}: {value}"
                )


def inspect_raw_ifc_properties(
    parser,
    max_doors=5
):
    """
    Print raw IFC properties.

    This is useful for debugging IFC
    PropertySet mappings.
    """

    print_separator(
        "RAW IFC PROPERTY INSPECTION"
    )

    doors = parser.get_doors()

    print(
        f"Total IfcDoor elements: "
        f"{len(doors)}"
    )

    for index, door in enumerate(
        doors[:max_doors],
        start=1
    ):

        print()
        print(
            f"Raw Door #{index}"
        )

        print("-" * 80)

        print(
            f"GlobalId: "
            f"{door.GlobalId}"
        )

        print(
            f"Name: "
            f"{door.Name}"
        )

        properties = (
            get_all_properties(
                door
            )
        )

        if not properties:

            print(
                "⚠️ No properties found."
            )

            continue

        print(
            f"Properties found: "
            f"{len(properties)}"
        )

        # Print important properties first
        important_properties = [

            "Größe Ausgang",

            "Größe Wandloch",

            "Größe laut Eingabe",

            "Von Raum",

            "zu Raum",

            "Ursprungsgeschoss",

            "Raumname",

            "Raumnummer",

            "Nominale B x H",

            "Nominale B x H x T",

        ]

        print()

        print(
            "Important properties:"
        )

        for property_name in (
            important_properties
        ):

            if property_name in properties:

                print(
                    f"  "
                    f"{property_name}: "
                    f"{properties[property_name]}"
                )

            else:

                print(
                    f"  "
                    f"{property_name}: "
                    f"NOT FOUND"
                )

        print()

        print(
            "All properties:"
        )

        for name, value in (
            properties.items()
        ):

            print(
                f"  {name}: {value}"
            )


def save_normalized_data(
    normalized_doors
):
    """
    Save normalized BIM data to JSON.

    This file is useful for debugging and
    can also be used later for frontend display.
    """

    output_file = (
        "normalized_doors.json"
    )

    try:

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                normalized_doors,
                f,
                ensure_ascii=False,
                indent=2
            )

        print()
        print(
            f"✅ Normalized data saved to: "
            f"{output_file}"
        )

    except Exception as e:

        print()
        print(
            f"❌ Failed to save normalized data: "
            f"{e}"
        )


# ============================================================
# Main
# ============================================================

def main():

    print_separator(
        "BIM AGENT - IFC MODEL INSPECTOR"
    )

    # --------------------------------------------------------
    # 1. Check IFC file
    # --------------------------------------------------------

    print(
        f"IFC file: {IFC_FILE}"
    )

    if not os.path.exists(
        IFC_FILE
    ):

        print()

        print(
            "❌ IFC file not found!"
        )

        print()

        print(
            "Please make sure your model is located at:"
        )

        print(
            f"    {IFC_FILE}"
        )

        return

    print(
        "✅ IFC file found."
    )

    # --------------------------------------------------------
    # 2. Load IFC
    # --------------------------------------------------------

    print_separator(
        "LOADING IFC MODEL"
    )

    try:

        parser = IFCParser(
            IFC_FILE
        )

    except Exception as e:

        print(
            "❌ Failed to load IFC model."
        )

        print(
            f"Error: {e}"
        )

        return

    print(
        "✅ IFC model loaded successfully."
    )

    # --------------------------------------------------------
    # 3. Model information
    # --------------------------------------------------------

    print_separator(
        "MODEL SUMMARY"
    )

    try:

        schema = (
            parser.get_schema()
        )

        doors = (
            parser.get_doors()
        )

        walls = (
            parser.get_walls()
        )

        spaces = (
            parser.get_spaces()
        )

        slabs = (
            parser.get_slabs()
        )

        print(
            f"IFC Schema: {schema}"
        )

        print(
            f"IfcDoor: {len(doors)}"
        )

        print(
            f"IfcWall: {len(walls)}"
        )

        print(
            f"IfcSpace: {len(spaces)}"
        )

        print(
            f"IfcSlab: {len(slabs)}"
        )

    except Exception as e:

        print(
            "❌ Failed to inspect model."
        )

        print(
            f"Error: {e}"
        )

        return

    # --------------------------------------------------------
    # 4. Raw IFC properties
    # --------------------------------------------------------

    inspect_raw_ifc_properties(
        parser
    )

    # --------------------------------------------------------
    # 5. Normalize BIM data
    # --------------------------------------------------------

    print_separator(
        "NORMALIZED BIM DATA"
    )

    try:

        normalized_doors = (
            normalize_all_doors(
                parser
            )
        )

    except Exception as e:

        print(
            "❌ Failed to normalize doors."
        )

        print(
            f"Error: {e}"
        )

        return

    print(
        f"Normalized doors: "
        f"{len(normalized_doors)}"
    )

    # --------------------------------------------------------
    # 6. Print normalized doors
    # --------------------------------------------------------

    for index, door in enumerate(
        normalized_doors,
        start=1
    ):

        print_door_properties(
            door,
            index
        )

    # --------------------------------------------------------
    # 7. Check required properties
    # --------------------------------------------------------

    check_required_properties(
        normalized_doors
    )

    # --------------------------------------------------------
    # 8. Save normalized data
    # --------------------------------------------------------

    save_normalized_data(
        normalized_doors
    )

    # --------------------------------------------------------
    # 9. Final summary
    # --------------------------------------------------------

    print_separator(
        "FINAL RESULT"
    )

    total = len(
        normalized_doors
    )

    width_available = sum(

        1

        for door in normalized_doors

        if door.get(
            "opening_width"
        ) is not None
    )

    wall_opening_available = sum(

        1

        for door in normalized_doors

        if door.get(
            "wall_opening_size"
        ) is not None
    )

    input_opening_available = sum(

        1

        for door in normalized_doors

        if door.get(
            "input_opening_size"
        ) is not None
    )

    print(
        f"Total doors: "
        f"{total}"
    )

    print(
        f"Door width available: "
        f"{width_available}/{total}"
    )

    print(
        f"Wall opening available: "
        f"{wall_opening_available}/{total}"
    )

    print(
        f"Input opening available: "
        f"{input_opening_available}/{total}"
    )

    print()

    if (
        width_available == total
        and
        wall_opening_available == total
        and
        input_opening_available == total
    ):

        print(
            "🎉 All required BIM properties "
            "were successfully extracted."
        )

        print()

        print(
            "The BIM data layer is ready "
            "for Agent tool calling."
        )

    else:

        print(
            "⚠️ Some required BIM properties "
            "are missing."
        )

        print()

        print(
            "Please inspect the RAW IFC PROPERTY "
            "INSPECTION section above."
        )

    print()
    print(
        "Done."
    )


# ============================================================
# Entry Point
# ============================================================

if __name__ == "__main__":
    main()