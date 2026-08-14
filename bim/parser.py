import ifcopenshell


class IFCParser:
    """
    IFC model parser.

    Responsible only for opening the IFC model
    and retrieving IFC elements.
    """

    def __init__(self, filepath: str):
        self.filepath = filepath
        self.model = ifcopenshell.open(filepath)

    def get_schema(self) -> str:
        return self.model.schema

    def get_doors(self):
        return self.model.by_type("IfcDoor")

    def get_walls(self):
        return self.model.by_type("IfcWall")

    def get_spaces(self):
        return self.model.by_type("IfcSpace")

    def get_slabs(self):
        return self.model.by_type("IfcSlab")

    def get_element_info(self, element):
        return {
            "id": element.GlobalId,
            "name": element.Name,
            "type": element.is_a(),
        }