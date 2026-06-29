from typing import List, Union

from simple_ddl_parser.utils import check_spec, remove_par






class Snowflake:
    def p_clone(self, p: List) -> None:
        pass

    def p_expression_cluster_by(self, p: List) -> None:
        pass

    def p_cluster_by(self, p: List) -> None:
        pass

    def p_multi_id_or_string(self, p: List) -> None:
        pass

    def p_table_property_equals(self, p: List) -> None:
        pass

    def p_expression_data_retention_time_in_days(self, p: List) -> None:
        pass

    def p_expression_max_data_extension_time_in_days(self, p: List) -> None:
        pass

    def p_expression_change_tracking(self, p: List) -> None:
        pass

    def p_comment_equals(self, p: List) -> None:
        pass

    def p_option_comment(self, p: List) -> None:
        pass

    def p_option_comment_equals(self, p: List) -> None:
        pass

    def p_tag(self, p: List) -> None:
        pass

    def p_row_access_policy(self, p: List) -> None:
        pass

    def p_tag_equals(self, p: List) -> None:
        pass

    def p_multiple_tag_equals(self, p: List) -> None:
        pass

    def p_option_order_noorder(self, p: List) -> None:
        pass

    def p_option_with_tag(self, p: List) -> None:
        pass

    def p_option_with_masking_policy(self, p: List) -> None:
        pass

    def p_option_with_row_access_policy(self, p: List) -> None:
        pass

    def p_expression_catalog(self, p: List) -> None:
        pass

    def p_expression_file_format(self, p: List) -> None:
        pass

    def p_expression_stage_file_format(self, p: List) -> None:
        pass

    def p_expression_table_format(self, p: List) -> None:
        pass

    def p_expression_auto_refresh(self, p: List) -> None:
        pass

    def p_expression_pattern(self, p: List) -> None:
        pass

    def p_recursive_pid(self, p: List) -> None:
        pass

    def p_as_virtual(self, p: List):
        pass
