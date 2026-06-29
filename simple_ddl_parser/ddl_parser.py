import re
from typing import Dict, List, Optional

from ply.lex import LexToken

from simple_ddl_parser import tokens as tok
from simple_ddl_parser.dialects import (
    HQL,
    MSSQL,
    PSQL,
    Athena,
    BaseSQL,
    BigQuery,
    IBMDb2,
    MySQL,
    Oracle,
    Redshift,
    Snowflake,
    SparkSQL,
)
from simple_ddl_parser.exception import SimpleDDLParserException
from simple_ddl_parser.parser import Parser


class DDLParserError(SimpleDDLParserException):
    pass


class Dialects(
    SparkSQL,
    Snowflake,
    BaseSQL,
    HQL,
    MySQL,
    MSSQL,
    Oracle,
    Redshift,
    BigQuery,
    IBMDb2,
    PSQL,
    Athena,
):
    pass


class DDLParser(Parser, Dialects):
    tokens = tok.tokens
    t_ignore = "\t  \r"

    SIMPLE_GENERIC_TYPE_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*<[^,<>]+>$")




    def parse_tags_symbols(self, t) -> Optional[LexToken]:
        pass



    def t_EQ(self, t: LexToken) -> LexToken:
        pass

    def t_DOT(self, t: LexToken) -> LexToken:
        pass

    def t_STRING_BASE(self, t: LexToken) -> LexToken:
        pass

    def t_DQ_STRING(self, t: LexToken) -> LexToken:
        pass

    def is_token_column_name(self, t: LexToken) -> bool:
        pass

    def is_creation_name(self, t: LexToken) -> bool:
        pass


    def t_COLLATE(self, t: LexToken):
        pass

    def t_AUTOINCREMENT(self, t: LexToken):
        pass

    def t_ID(self, t: LexToken):
        pass






    def p_id(self, p):
        pass

    def p_id_or_string(self, p):
        pass

    def p_string(self, p):
        pass

    def t_error(self, t: LexToken):
        raise DDLParserError("Unknown symbol %r" % (t.value[0],))



def parse_from_file(
    file_path: str,
    encoding: Optional[str] = "utf-8",
    parser_settings: Optional[dict] = None,
    **kwargs,
) -> List[Dict]:
    """get useful data from ddl"""
    with open(file_path, "r", encoding=encoding) as df:
        return DDLParser(df.read(), **(parser_settings or {})).run(
            file_path=file_path, **kwargs
        )
