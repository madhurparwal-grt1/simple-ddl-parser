from dataclasses import dataclass

from simple_ddl_parser.output.base_data import BaseData
from simple_ddl_parser.output.dialects import CommonDialectsFieldsMixin, dialect_by_name

__all__ = [
    "TableData",
]




class TableData:
    cls_prefix = "Dialect"




    def __new__(cls, *args, **kwargs):
        return cls.__new__(*args, **kwargs)
