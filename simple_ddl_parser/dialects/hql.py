from typing import List

from simple_ddl_parser.utils import check_spec, remove_par


class HQL:
    def p_expression_location(self, p: List) -> None:
        pass

    def p_expression_clustered(self, p: List) -> None:
        pass

    def p_expression_into_buckets(self, p: List) -> None:
        pass

    def p_row_format(self, p: List) -> None:
        pass

    def p_expression_row_format(self, p: List) -> None:
        pass

    def p_expression_with_serde(self, p: List) -> None:
        pass

    def p_expression_tblproperties(self, p: List) -> None:
        pass

    def p_multi_assignments(self, p: List) -> None:
        pass

    def p_assignment(self, p: List) -> None:
        pass

    def p_expression_comment(self, p: List) -> None:
        pass

    def p_expression_terminated_by(self, p: List) -> None:
        pass

    def p_expression_map_keys_terminated_by(self, p: List) -> None:
        pass

    def p_expression_skewed_by(self, p: List) -> None:
        pass

    def p_expression_collection_terminated_by(self, p: List) -> None:
        pass

    def p_expression_stored_as(self, p: List) -> None:
        pass

    def p_expression_partitioned_by_hql(self, p: List) -> None:
        pass

    def p_pid_with_type(self, p: List) -> None:
        pass
