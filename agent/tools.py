import json

from langchain_core.tools import tool

from bim.parser import IFCParser
from bim.normalizer import normalize_all_doors

from rules.door_width import (
    check_door_width
)

from rules.door_opening import (
    check_door_opening_consistency
)


IFC_FILE = "data/model.ifc"


def load_normalized_doors():

    parser = IFCParser(
        IFC_FILE
    )

    return normalize_all_doors(
        parser
    )


@tool
def check_door_width_tool():
    """
    Check the clear opening width of
    all doors in the IFC model.

    Use this tool when the user asks about:

    - door width
    - clear opening width
    - door accessibility
    - door size
    - insufficient door width

    The current demo threshold is 900 mm.
    """

    doors = load_normalized_doors()

    results = []

    for door in doors:

        result = check_door_width(
            door
        )

        results.append(
            result
        )

    return json.dumps(
        results,
        ensure_ascii=False,
        indent=2
    )


@tool
def check_door_opening_tool():
    """
    Check consistency between:

        Größe Wandloch

    and:

        Größe laut Eingabe

    Use this tool when the user asks about:

    - door opening consistency
    - wall opening dimensions
    - opening size mismatch
    - BIM modeling consistency
    """

    doors = load_normalized_doors()

    results = []

    for door in doors:

        result = (
            check_door_opening_consistency(
                door
            )
        )

        results.append(
            result
        )

    return json.dumps(
        results,
        ensure_ascii=False,
        indent=2
    )


@tool
def get_bim_model_summary():
    """
    Return a summary of the BIM model.

    Includes:
        IFC schema
        number of doors
        number of walls
        number of spaces
    """

    parser = IFCParser(
        IFC_FILE
    )

    summary = {

        "schema":
            parser.get_schema(),

        "doors":
            len(
                parser.get_doors()
            ),

        "walls":
            len(
                parser.get_walls()
            ),

        "spaces":
            len(
                parser.get_spaces()
            ),

        "slabs":
            len(
                parser.get_slabs()
            ),
    }

    return json.dumps(
        summary,
        ensure_ascii=False,
        indent=2
    )