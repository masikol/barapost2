
from ont_fast5_api.fast5_read import Fast5Read

from src.containers.HTSRecord import HTSRecord


class Fast5(HTSRecord):

    __slots__ = ('record')

    def __init__(self, record : Fast5Read) -> None:
        self.record = record

    def __str__(self) -> str:
        return f'''record : {self.record}.\n'''

    def __repr__(self) -> str:
        return f'''Fast5(
    record={self.record!r},
)'''

    def get_seq_id(self) -> str:
        return self.record.get_read_id()
