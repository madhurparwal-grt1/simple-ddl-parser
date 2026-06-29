import json
import logging
import os
from typing import Dict, List

from simple_ddl_parser.output.dialects import dialects_clean_up
from simple_ddl_parser.output.table_data import TableData
from simple_ddl_parser.utils import get_table_id

logger = logging.getLogger("simple_ddl_parser")


class Output:

    def __init__(
        self, parser_output: List[Dict], output_mode: str, group_by_type: bool
    ) -> None:
        self.output_mode = output_mode
        if output_mode == "bigquery":
            self.schema_key = "dataset"
        else:
            self.schema_key = "schema"
        self.group_by_type = group_by_type
        self.parser_output = parser_output

        self.final_result = []
        self.tables_dict = {}

    def get_table_from_tables_data(self, schema: str, table_name: str) -> Dict:
        pass


    def add_index_to_table(self, statement: Dict) -> None:
        pass

    def add_alter_to_table(self, statement: Dict) -> None:
        pass

    def process_statement_data(self, statement_data: Dict) -> Dict:
        pass






def dump_data_to_file(table_name: str, dump_path: str, data: List[Dict]) -> None:
    """method to dump json schema"""
    if not os.path.isdir(dump_path):
        os.makedirs(dump_path, exist_ok=True)
    with open("{}/{}_schema.json".format(dump_path, table_name), "w+") as schema_file:
        json.dump(data, schema_file, indent=1)
