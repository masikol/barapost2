
import math
import statistics
from typing import Sequence, TypeAlias

from src.containers.SeqRecord import SeqRecord


SeqPacket : TypeAlias = Sequence[SeqRecord]


class Fastq(SeqRecord):

    __slots__ = (
        'header',
        'seq',
        'comment',
        'quality',
        'phred_offset',
        'average_quality',
    )

    def __init__(self,
                 header : str,
                 seq : str,
                 comment : str,
                 quality : str,
                 phred_offset : int = 33):
        self.header : str = header
        self.seq : str = seq
        self.comment : str = comment
        self.quality: str = quality
        self.phred_offset: int = phred_offset # arg parsing ensures that phred_offset is valid
        self._average_quality : float | None = None

    def get_average_quality(self) -> float:
        if self._average_quality is None:
            self._average_quality = self._calc_average_quality()
        return self._average_quality

    def _calc_average_quality(self) -> float:
        avg_error_prob = statistics.mean(
            map(self._phred_char_to_pe, self.quality)
        )
        return round(
            pe_to_Q(avg_error_prob),
            2
        )

    def _phred_char_to_pe(self, char : str) -> float:
        # pe is error probability
        Q : int = ord(char) - self.phred_offset
        return Q_to_pe(Q)

    def __str__(self) -> str:
        seq_concise     = self._get_consice_str(self.seq)
        quality_concise = self._get_consice_str(self.quality)
        return f'''header: {self.header},
seq: {seq_concise},
comment: {self.comment},
quality: {quality_concise}.\n'''

    def __repr__(self) -> str:
        seq_concise     = self._get_consice_str(self.seq)
        quality_concise = self._get_consice_str(self.quality)
        return f'''Fastq(
    header={self.header!r}, 
    sequence={seq_concise!r}, 
    comment={self.comment!r}, 
    quality={quality_concise!r}
)'''

    def _get_consice_str(self, string: str) -> str:
        n_chars_show = 30
        if len(self.seq) <= n_chars_show*2:
            return self.seq
        n_chars_omitted = len(self.seq) - 2*n_chars_show
        return '{}../{:,}chars/..{}'.format(
            string[:n_chars_show],
            n_chars_omitted,
            string[-n_chars_show:]
        )

    def get_seq_id(self) -> str:
        return self.header.partition(' ')[0]

    def copy(self) -> 'Fastq':
        return Fastq(
            header=self.header,
            seq=self.seq,
            comment=self.comment,
            quality=self.quality
        )


def Q_to_pe(Q : int | float) -> float:
    power = -Q / 10.0
    return float(10.0 ** power)


def pe_to_Q(error_prob : float) -> float:
    return -10.0 * math.log10(error_prob)


def make_quality_dict(packet : SeqPacket) -> dict[str, float | None]:
    first_record = next(iter(packet))
    if isinstance(first_record, Fastq):
        return {
            sr.get_seq_id() : sr.get_average_quality()
                for sr in packet
        }
    return {
        sr.get_seq_id() : None for sr in packet
    }
