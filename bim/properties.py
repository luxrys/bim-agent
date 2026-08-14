def _unwrap_value(value):
    """
    Convert IFC wrapped values into normal Python values.
    """

    if value is None:
        return None

    if hasattr(value, "wrappedValue"):
        return value.wrappedValue

    return value


def _safe_iter(value):
    """
    Safely iterate over IFC attributes.

    Some IFC attributes may return None instead
    of an empty tuple/list.
    """

    if value is None:
        return []

    return value


# ============================================================
# Property Value Extraction
# ============================================================

def _extract_property_value(prop):
    """
    Extract actual Python value from an IFC property.
    """

    if prop is None:
        return None

    # --------------------------------------------------------
    # IfcPropertySingleValue
    # --------------------------------------------------------

    if hasattr(
        prop,
        "NominalValue"
    ):

        return _unwrap_value(
            prop.NominalValue
        )

    # --------------------------------------------------------
    # IfcPropertyEnumeratedValue
    # --------------------------------------------------------

    if hasattr(
        prop,
        "EnumerationValues"
    ):

        values = (
            prop.EnumerationValues
        )

        if values:

            return _unwrap_value(
                values[0]
            )

    return None


# ============================================================
# Search Property Definition
# ============================================================

def _search_complex_property(
    complex_property,
    property_name
):
    """
    Recursively search an IfcComplexProperty.
    """

    if complex_property is None:
        return None

    properties = _safe_iter(
        getattr(
            complex_property,
            "HasProperties",
            None
        )
    )

    for prop in properties:

        if prop is None:
            continue

        # Direct match
        if getattr(
            prop,
            "Name",
            None
        ) == property_name:

            value = _extract_property_value(
                prop
            )

            if value is not None:
                return value

        # Nested complex property
        if prop.is_a(
            "IfcComplexProperty"
        ):

            value = _search_complex_property(
                prop,
                property_name
            )

            if value is not None:
                return value

    return None


def _search_property_definition(
    definition,
    property_name
):
    """
    Search an IFC property definition.

    Supports:

    - IfcPropertySet
    - IfcElementQuantity
    - IfcComplexProperty
    """

    if definition is None:
        return None

    # --------------------------------------------------------
    # IfcPropertySet / property containers
    # --------------------------------------------------------

    properties = _safe_iter(
        getattr(
            definition,
            "HasProperties",
            None
        )
    )

    for prop in properties:

        if prop is None:
            continue

        prop_name = getattr(
            prop,
            "Name",
            None
        )

        # Direct property match
        if prop_name == property_name:

            value = _extract_property_value(
                prop
            )

            if value is not None:
                return value

        # Complex property
        if prop.is_a(
            "IfcComplexProperty"
        ):

            value = _search_complex_property(
                prop,
                property_name
            )

            if value is not None:
                return value

    # --------------------------------------------------------
    # Generic Properties attribute
    # --------------------------------------------------------

    properties = _safe_iter(
        getattr(
            definition,
            "Properties",
            None
        )
    )

    for prop in properties:

        if prop is None:
            continue

        if getattr(
            prop,
            "Name",
            None
        ) == property_name:

            value = _extract_property_value(
                prop
            )

            if value is not None:
                return value

    return None


# ============================================================
# Get Single Property
# ============================================================

def get_property_value(
    element,
    property_name
):
    """
    Retrieve a property from an IFC element.

    Search order:

    1. Instance PropertySets
    2. IFC Type PropertySets
    """

    if element is None:
        return None

    # --------------------------------------------------------
    # 1. Instance properties
    # --------------------------------------------------------

    relationships = _safe_iter(
        getattr(
            element,
            "IsDefinedBy",
            None
        )
    )

    for relationship in relationships:

        if relationship is None:
            continue

        if not relationship.is_a(
            "IfcRelDefinesByProperties"
        ):
            continue

        definition = getattr(
            relationship,
            "RelatingPropertyDefinition",
            None
        )

        value = _search_property_definition(
            definition,
            property_name
        )

        if value is not None:
            return value

    # --------------------------------------------------------
    # 2. Type properties
    # --------------------------------------------------------

    type_relationships = _safe_iter(
        getattr(
            element,
            "IsTypedBy",
            None
        )
    )

    for type_relationship in type_relationships:

        if type_relationship is None:
            continue

        relating_type = getattr(
            type_relationship,
            "RelatingType",
            None
        )

        if relating_type is None:
            continue

        property_sets = _safe_iter(
            getattr(
                relating_type,
                "HasPropertySets",
                None
            )
        )

        for property_set in property_sets:

            value = _search_property_definition(
                property_set,
                property_name
            )

            if value is not None:
                return value

    return None


# ============================================================
# Collect All Properties
# ============================================================

def _collect_complex_properties(
    complex_property,
    result
):
    """
    Recursively collect properties from
    an IfcComplexProperty.
    """

    if complex_property is None:
        return

    properties = _safe_iter(
        getattr(
            complex_property,
            "HasProperties",
            None
        )
    )

    for prop in properties:

        if prop is None:
            continue

        prop_name = getattr(
            prop,
            "Name",
            None
        )

        if prop_name is None:
            continue

        value = _extract_property_value(
            prop
        )

        if value is not None:

            result[prop_name] = value

        # Nested complex property
        if prop.is_a(
            "IfcComplexProperty"
        ):

            _collect_complex_properties(
                prop,
                result
            )


def _collect_properties(
    definition,
    result
):
    """
    Collect all properties from one
    IFC property definition.
    """

    if definition is None:
        return

    # --------------------------------------------------------
    # HasProperties
    # --------------------------------------------------------

    properties = _safe_iter(
        getattr(
            definition,
            "HasProperties",
            None
        )
    )

    for prop in properties:

        if prop is None:
            continue

        prop_name = getattr(
            prop,
            "Name",
            None
        )

        if prop_name is None:
            continue

        value = _extract_property_value(
            prop
        )

        if value is not None:

            result[prop_name] = value

        # Complex property
        if prop.is_a(
            "IfcComplexProperty"
        ):

            _collect_complex_properties(
                prop,
                result
            )

    # --------------------------------------------------------
    # Generic Properties
    # --------------------------------------------------------

    properties = _safe_iter(
        getattr(
            definition,
            "Properties",
            None
        )
    )

    for prop in properties:

        if prop is None:
            continue

        prop_name = getattr(
            prop,
            "Name",
            None
        )

        if prop_name is None:
            continue

        value = _extract_property_value(
            prop
        )

        if value is not None:

            result[prop_name] = value


# ============================================================
# Get All Properties
# ============================================================

def get_all_properties(
    element
):
    """
    Extract all available properties from
    an IFC element.

    This function is intentionally robust
    against None IFC attributes.
    """

    result = {}

    if element is None:
        return result

    # --------------------------------------------------------
    # Instance properties
    # --------------------------------------------------------

    relationships = _safe_iter(
        getattr(
            element,
            "IsDefinedBy",
            None
        )
    )

    for relationship in relationships:

        if relationship is None:
            continue

        if not relationship.is_a(
            "IfcRelDefinesByProperties"
        ):
            continue

        definition = getattr(
            relationship,
            "RelatingPropertyDefinition",
            None
        )

        _collect_properties(
            definition,
            result
        )

    # --------------------------------------------------------
    # Type properties
    # --------------------------------------------------------

    type_relationships = _safe_iter(
        getattr(
            element,
            "IsTypedBy",
            None
        )
    )

    for type_relationship in type_relationships:

        if type_relationship is None:
            continue

        relating_type = getattr(
            type_relationship,
            "RelatingType",
            None
        )

        if relating_type is None:
            continue

        property_sets = _safe_iter(
            getattr(
                relating_type,
                "HasPropertySets",
                None
            )
        )

        for property_set in property_sets:

            _collect_properties(
                property_set,
                result
            )

    return result