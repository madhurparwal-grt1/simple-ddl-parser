import re
from collections import defaultdict
from copy import deepcopy
from typing import Any, Dict, List, Optional, Tuple, Union

from simple_ddl_parser.utils import check_spec, remove_par

auth = "AUTHORIZATION"


class AfterColumns:

    def p_expression_partition_by(self, p: List) -> None:
        pass

    def p_partition_definition_block(self, p: List) -> None:
        pass

    def p_partition_definition_items(self, p: List) -> None:
        pass

    def p_partition_definition_item(self, p: List) -> None:
        pass


class Database:
    def p_expression_create_database(self, p: List) -> None:
        pass

    def p_database_base(self, p: List) -> None:
        pass


class TableSpaces:

    def p_expression_create_tablespace(self, p: List) -> None:
        pass

    def p_properties(self, p: List) -> None:
        pass

    def p_property(self, p: List) -> None:
        pass


class Table:


    def p_create_table(self, p: List):
        pass


class Column:
    def p_column_property(self, p: List):
        pass



    def p_c_type(self, p: List) -> None:
        pass








    def p_column(self, p: List) -> None:
        pass




    def p_autoincrement(self, p: List) -> None:
        pass

    def p_defcolumn(self, p: List) -> None:
        pass


    def p_check_ex(self, p: List) -> None:
        pass


class Schema:
    def p_expression_schema(self, p: List) -> None:
        pass



    def p_c_schema(self, p: List) -> None:
        pass

    def p_create_schema(self, p: List) -> None:
        pass


    def p_create_database(self, p: List) -> None:
        pass


class Drop:
    def p_expression_drop_table(self, p: List) -> None:
        pass

    def p_expression_drop_database(self, p: List) -> None:
        pass


class Type:
    def p_multiple_column_names(self, p: List) -> None:
        pass




    def p_type_definition(self, p: List) -> None:  # noqa: C901
        pass

    def p_expression_type_as(self, p: List) -> None:
        pass

    def p_type_name(self, p: List) -> None:
        pass

    def p_type_create(self, p: List) -> None:
        pass


class Domain:
    def p_expression_domain_as(self, p: List) -> None:
        pass

    def p_domain_name(self, p: List) -> None:
        pass


class AlterTable:
    def p_expression_alter(self, p: List) -> None:
        pass



    def p_alter_column_modify(self, p: List) -> None:
        pass

    def p_alter_column_change(self, p: List) -> None:
        pass

    def p_alter_drop_column(self, p: List) -> None:
        pass

    def p_alter_drop_foreign(self, p: List) -> None:
        pass

    def p_alter_rename_column(self, p: List) -> None:
        pass

    def p_alter_column_add(self, p: List) -> None:
        pass

    def p_alter_auto_increment(self, p: List) -> None:
        pass

    def p_alter_primary_key(self, p: List) -> None:
        pass

    def p_alter_unique(self, p: List) -> None:
        pass


    def p_alter_default(self, p: List) -> None:
        pass

    def p_alter_check(self, p: List) -> None:
        pass

    def p_alter_foreign(self, p: List) -> None:
        pass

    def p_alt_table_name(self, p: List) -> None:
        pass


class Comment:
    def p_comment_value(self, p: List):
        pass

    def p_expression_comment_on(self, p: List):
        pass


class BaseSQL(
    Database,
    Table,
    Drop,
    Domain,
    Column,
    AfterColumns,
    AlterTable,
    Type,
    Schema,
    TableSpaces,
    Comment,
):


    def p_multi_id_equals(self, p: List) -> None:
        pass

    def p_id_equals(self, p: List) -> None:
        pass

    def p_expression_index(self, p: List) -> None:
        pass

    def p_index_table_name(self, p: List) -> None:
        pass

    def p_c_index(self, p: List) -> None:
        pass

    def p_create_index(self, p: List) -> None:
        pass


    def p_expression_table(self, p: List) -> None:  # noqa R701
        pass






    def p_likke(self, p: List) -> None:
        pass

    def p_expression_like_table(self, p: List) -> None:
        pass

    def p_t_name(self, p: List) -> None:
        pass

    def p_table_name(self, p: List) -> None:
        pass

    def p_expression_seq(self, p: List) -> None:
        pass

    def p_seq_name(self, p: List) -> None:
        pass

    def p_create_seq(self, p: List) -> None:
        pass

    def p_tid(self, p: List) -> None:
        pass



    def p_dot_id_or_id(self, p: List) -> None:
        pass

    def p_dot_id(self, p: List) -> None:
        pass

    def p_null(self, p: List) -> None:
        pass

    def p_f_call(self, p: List) -> None:
        pass

    def p_multi_id(self, p: List) -> None:
        pass

    def p_funct_args(self, p: List) -> None:
        pass

    def p_funct(self, p: List) -> None:
        pass

    def p_multiple_funct(self, p: List) -> None:
        pass

    def p_funct_expr(self, p: List) -> None:
        pass

    def p_default(self, p: List) -> None:
        pass



    def p_enforced(self, p: List) -> None:
        pass

    def p_collate(self, p: List) -> None:
        pass

    def p_constraint(self, p: List) -> None:
        pass

    def p_generated(self, p: List) -> None:
        pass


    def p_gen_always(self, p: List) -> None:
        pass

    def p_in_statement(self, p: List) -> None:
        pass

    def p_multi_id_statement(self, p: List) -> None:
        pass

    def p_check_st(self, p: List) -> None:
        pass

    def p_check_pid(self, p: List) -> None:
        pass

    def p_using_tablespace(self, p: List) -> None:
        pass

    def p_pid(self, p: List) -> None:
        pass

    def p_index_pid(self, p: List) -> None:
        pass

    def p_foreign(self, p):
        pass

    def p_ref(self, p: List) -> None:
        pass


    def p_expression_primary_key(self, p):
        pass

    def p_uniq(self, p: List) -> None:
        pass

    def p_statem_by_id(self, p: List) -> None:
        pass

    def p_pkey(self, p: List) -> None:
        pass


    def p_pkey_statement(self, p: List) -> None:
        pass

    def p_comment(self, p: List) -> None:
        pass

    def p_tablespace(self, p: List) -> None:
        pass

    def p_expr_tablespace(self, p: List) -> None:
        pass

    def p_by_smthg(self, p):
        pass
