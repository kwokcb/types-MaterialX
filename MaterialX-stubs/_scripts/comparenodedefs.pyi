from dataclasses import dataclass
from enum import Enum

def loadStandardLibraries():
    """Load and return the standard MaterialX libraries as a document."""
def getStandardTypes(stdlib):
    """Extract the set of standard type names from library TypeDefs."""
def buildTypeGroups(stdlib):
    """
    Build type groups from standard library TypeDefs.
    Derives colorN, vectorN, matrixNN groups from type naming patterns.
    """
def buildTypeGroupVariables(typeGroups):
    '''Build type group variables (e.g., colorM from colorN) for "must differ" constraints.'''
def parseSpecTypes(typeStr):
    '''
    Parse a specification type string into (types, typeRef).

    Supported patterns:
      - Simple types: "float", "color3"
      - Comma-separated: "float, color3"
      - Union with "or": "BSDF or VDF", "BSDF, EDF, or VDF"
      - Type references: "Same as bg", "Same as in1 or float"
    '''
def expandTypeSet(types, typeGroups, typeGroupVariables):
    """Expand type groups to concrete types. Returns list of (concreteType, groupName) tuples."""

class MatchType(Enum):
    """Types of signature matches between spec and library."""
    EXACT = 'exact'
    DIFFERENT_INPUTS = 'different_inputs'

class DiffType(Enum):
    """Categories of differences between spec and library, with display labels."""
    SPEC_COLUMN_MISMATCH = 'Column Count Mismatches in Specification'
    SPEC_EMPTY_PORT_NAME = 'Empty Port Names in Specification'
    SPEC_UNRECOGNIZED_TYPE = 'Unrecognized Types in Specification'
    NODE_MISSING_IN_LIBRARY = 'Nodes in Specification but not Data Library'
    NODE_MISSING_IN_SPEC = 'Nodes in Data Library but not Specification'
    SIGNATURE_DIFFERENT_INPUTS = 'Nodes with Different Input Sets'
    SIGNATURE_MISSING_IN_LIBRARY = 'Node Signatures in Specification but not Data Library'
    SIGNATURE_MISSING_IN_SPEC = 'Node Signatures in Data Library but not Specification'
    DEFAULT_MISMATCH = 'Default Value Mismatches'

@dataclass
class PortInfo:
    """Information about an input or output port from the specification."""
    name: str
    types: set = ...
    typeRef: str = ...
    default: str = ...
    def __init__(self, name, types=..., typeRef=..., default=...) -> None: ...

@dataclass(frozen=True)
class NodeSignature:
    """A typed combination of inputs and outputs, corresponding to one nodedef."""
    inputs: tuple
    outputs: tuple
    @classmethod
    def create(cls, inputs, outputs):
        """Create a NodeSignature from input/output dicts of name -> type."""
    def __hash__(self): ...
    def __eq__(self, other): ...
    def __init__(self, inputs, outputs, _displayInputs=..., _displayOutputs=...) -> None: ...

@dataclass
class NodeInfo:
    """A node and its supported signatures."""
    name: str
    signatures: set = ...
    def __init__(self, name, signatures=..., _specInputs=...) -> None: ...

@dataclass
class Difference:
    """A difference found between spec and data library."""
    diffType: DiffType
    node: str
    port: str = ...
    signature: NodeSignature = ...
    extraInLib: tuple = ...
    extraInSpec: tuple = ...
    valueType: str = ...
    specDefault: str = ...
    libDefault: str = ...
    def __init__(self, diffType, node, port=..., signature=..., extraInLib=..., extraInSpec=..., valueType=..., specDefault=..., libDefault=...) -> None: ...

def formatDifference(diff):
    """Format a Difference for display, returning a list of lines."""
def buildGeompropNames(stdlib):
    """Extract geomprop names from standard library GeomPropDefs."""
def getComponentCount(typeName):
    """Get the number of components for a MaterialX type, or None if unknown."""
def expandDefaultPlaceholder(placeholder, typeName):
    """Expand a placeholder (0, 1, 0.5) to a type-appropriate value string."""
def parseSpecDefault(value, specDefaultNotation):
    """Parse specification default value notation into normalized form."""
def expandSpecDefaultToValue(specDefault, valueType, geompropNames):
    """Parse a spec default to a typed MaterialX value. Returns (value, isGeomprop)."""
def formatDefaultValue(value, valueType, geompropNames):
    """Format a default value for display using spec notation (__zero__, etc.)."""
def parseMarkdownTable(lines, startIdx):
    """Parse a markdown table. Returns (rows, columnMismatchCount, endIndex)."""
def isValidTypeGroupAssignment(driverNames, combo, typeGroupVariables):
    """
    Check if type assignments satisfy group constraints (e.g., colorN ports must
    match, colorM must differ from colorN). Returns (isValid, typeAssignment).
    """
def expandSpecSignatures(inputs, outputs, typeGroups, typeGroupVariables):
    '''
    Expand spec port definitions into concrete NodeSignatures.
    Handles type groups, type group variables, and "Same as X or Y" patterns.
    '''
def resolveTypeAssignment(baseAssignment, allPorts):
    '''Resolve "Same as X" references to complete port type assignments.'''
def resolvePortTypeRefs(ports) -> None:
    """Resolve type references between ports by copying types. Modifies ports in place."""
def parseSpecDocument(specPath, stdlib, geompropNames):
    """Parse a specification markdown document. Returns (nodes, invalidEntries)."""
def loadDataLibrary(mtlxPath):
    """Load a data library MTLX document. Returns (nodes, defaults)."""
def compareSignatureDefaults(nodeName, signature, specNode, libDefaults, geompropNames):
    """Compare default values for a matching signature. Returns list of Differences."""
def findLibraryMatch(specSig, libSigs):
    """Find a matching library signature. Returns (matchType, libSig, extraInLib, extraInSpec)."""
def compareNodes(specNodes, libNodes, libDefaults, geompropNames, compareDefaults: bool = False):
    """Compare nodes between spec and library. Returns list of Differences."""
def printDifferences(differences) -> None:
    """Print the differences in a formatted way."""
def main() -> None: ...
