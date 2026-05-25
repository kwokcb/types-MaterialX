from _typeshed import Incomplete
from pathlib import Path

DOXYGEN_XML_DIR: Incomplete
PYBIND_DIR: Incomplete

class DocExtractor:
    """Extracts documentation from Doxygen XML files and builds a lookup table."""
    xml_dir: Incomplete
    class_docs: dict[str, str]
    func_docs: dict[str, dict]
    func_lookup: dict[str, dict]
    def __init__(self, xml_dir: Path) -> None: ...
    def extract(self) -> None: ...

class DocInserter:
    """Inserts documentation into pybind11 binding files."""
    extractor: Incomplete
    pybind_dir: Incomplete
    force_replace: Incomplete
    class_pattern: Incomplete
    def_pattern: Incomplete
    skip_pattern: Incomplete
    def __init__(self, extractor: DocExtractor, pybind_dir: Path, force_replace: bool = False) -> None: ...
    def process_all_files(self) -> None: ...

def main(): ...
