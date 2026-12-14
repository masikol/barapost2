
from src.containers.HTSRecord import HTSRecord


class SeqRecord(HTSRecord):

    def __init__(self) -> None:
        self.seq: str ='STUB'
        raise NotImplementedError()

    def copy(self) -> 'SeqRecord':
        raise NotImplementedError()

    def get_seq(self) -> str:
        return self.seq
