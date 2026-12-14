
from ont_fast5_api.fast5_interface import get_fast5_file

from src.containers.Fast5 import Fast5
from src.reader_system.FileReader import FileReader


class Fast5Reader(FileReader):

    def _check_file_end(self, record : Fast5) -> bool:
        return False


    def _read_single_record(self) -> Fast5:
        try:
            record = next(self.reader_iterator)
        except StopIteration:
            raise
        return Fast5(record=record)


    def open(self) -> None:
        self.reader = get_fast5_file(self._curr_file_path, mode='r')
        self.reader_iterator = iter(self.reader.get_reads())


    def close(self) -> None:
        self.reader.close()

    def _count_records_in_curr_file(self) -> int:
        f5 = get_fast5_file(self._curr_file_path, mode='r')
        return len(f5.get_read_ids())
