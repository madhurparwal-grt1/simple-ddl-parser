import re
from typing import Callable, Dict, Iterable, List, Optional, Union

from simple_ddl_parser.exception import SimpleDDLParserException

OutputPayload = Union[List[Dict], Dict]
CustomSchemaFunc = Callable[[OutputPayload], List[Dict]]

_CUSTOM_OUTPUT_SCHEMAS: Dict[str, CustomSchemaFunc] = {}


def register_custom_output_schema(name: str, handler: CustomSchemaFunc) -> None:
    if not name or not isinstance(name, str):
        raise SimpleDDLParserException(
            "Custom output schema name must be a non-empty string."
        )
    if not callable(handler):
        raise SimpleDDLParserException("Custom output schema handler must be callable.")
    _CUSTOM_OUTPUT_SCHEMAS[name.lower()] = handler


def unregister_custom_output_schema(name: str) -> None:
    _CUSTOM_OUTPUT_SCHEMAS.pop(name.lower(), None)


def list_custom_output_schemas() -> List[str]:
    return sorted(_CUSTOM_OUTPUT_SCHEMAS.keys())


def apply_custom_output_schema(
    custom_output_schema: Union[str, CustomSchemaFunc], output: OutputPayload
) -> List[Dict]:
    if callable(custom_output_schema):
        return custom_output_schema(output)
    schema_name = custom_output_schema.lower()
    handler = _CUSTOM_OUTPUT_SCHEMAS.get(schema_name)
    if handler is None:
        supported = ", ".join(list_custom_output_schemas())
        raise SimpleDDLParserException(
            "Custom output schema can be one of the following: " f"[{supported}]"
        )
    return handler(output)


_BQ_TYPE_MAP = {
    "INT": "INTEGER",
    "INTEGER": "INTEGER",
    "BIGINT": "INTEGER",
    "SMALLINT": "INTEGER",
    "TINYINT": "INTEGER",
    "INT64": "INTEGER",
    "FLOAT": "FLOAT",
    "FLOAT64": "FLOAT",
    "DOUBLE": "FLOAT",
    "REAL": "FLOAT",
    "NUMERIC": "NUMERIC",
    "DECIMAL": "NUMERIC",
    "BIGNUMERIC": "BIGNUMERIC",
    "CHAR": "STRING",
    "NCHAR": "STRING",
    "VARCHAR": "STRING",
    "NVARCHAR": "STRING",
    "STRING": "STRING",
    "TEXT": "STRING",
    "BOOL": "BOOL",
    "BOOLEAN": "BOOL",
    "DATE": "DATE",
    "TIME": "TIME",
    "DATETIME": "DATETIME",
    "TIMESTAMP": "TIMESTAMP",
    "JSON": "JSON",
    "GEOGRAPHY": "GEOGRAPHY",
    "BYTES": "BYTES",
}

_ARRAY_RE = re.compile(r"^ARRAY<(.+)>$", re.IGNORECASE)
_STRUCT_RE = re.compile(r"^STRUCT<(.+)>$", re.IGNORECASE)








register_custom_output_schema("bigquery", _to_bigquery_schema)
