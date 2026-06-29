from copy import deepcopy
from dataclasses import dataclass, field
from typing import Any, Dict, Hashable, List, Optional

from simple_ddl_parser.utils import normalize_name


@dataclass
class BaseData:

    __d_name__ = "sql"

    table_name: str = None
    init_data: dict = field(default=None, metadata={"exclude_always": True})
    output_mode: str = field(default="sql", metadata={"exclude_always": True})
    schema: Optional[str] = field(default=None)
    primary_key: Optional[List[str]] = field(default=None)
    columns: Optional[List[dict]] = field(default_factory=list)
    alter: Optional[Dict] = field(default_factory=dict)
    checks: Optional[List] = field(default_factory=list)
    index: Optional[List] = field(default_factory=list)
    partitioned_by: Optional[List] = field(default_factory=list)
    constraints: Optional[Dict] = field(
        default_factory=dict, metadata={"exclude_if_not_provided": True}
    )
    tablespace: Optional[str] = None
    if_not_exists: Optional[bool] = field(
        default=False, metadata={"exclude_if_not_provided": True}
    )
    if_exists: Optional[bool] = field(
        default=False, metadata={"exclude_if_not_provided": True}
    )
    partition_by: Optional[dict] = field(
        default_factory=dict, metadata={"exclude_if_not_provided": True}
    )
    table_properties: Optional[dict] = field(
        default_factory=dict, metadata={"exclude_if_empty": True}
    )

    replace: Optional[bool] = field(
        default=None, metadata={"exclude_if_not_provided": True}
    )
    comment: Optional[str] = field(default=None, metadata={"exclude_if_empty": True})
    like: Optional[dict] = field(
        default_factory=dict,
        metadata={"exclude_if_not_provided": True},
    )
    unique: Optional[list] = field(
        default_factory=list, metadata={"exclude_always": True}
    )
    unique_statement: Optional[list] = field(
        default_factory=list, metadata={"exclude_always": True}
    )
    ref_columns: Optional[List[Dict]] = field(
        default_factory=list, metadata={"exclude_always": True}
    )
    references: Optional[List[Dict]] = field(
        default_factory=list, metadata={"exclude_always": True}
    )

    def post_process(self):
        pass

    def get(self, value: Hashable, default: Any = None) -> Any:
        return self.__dict__.get(value, default)

    def update(self, input_dict: dict) -> None:
        self.__dict__.update(input_dict)


    def __iter__(self):
        for x in self.__dict__:
            yield x

    def __post_init__(self):
        self.set_unique_columns()
        self.populate_keys()
        self.normalize_ref_columns_in_final_output()
        self.normalize_indexes_in_final_output()
        self.post_process()





    def populate_keys(self) -> None:
        pass








    def prepare_alter_columns(self, statement: Dict) -> None:
        pass


    @staticmethod
    def prepare_ref_statement(ref_statement: Dict):
        pass

    def create_alter_column_references(
        self, index: int, column: Dict, ref_statement: Dict
    ) -> Dict:
        pass













