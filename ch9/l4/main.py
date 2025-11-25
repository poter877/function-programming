from enum import Enum
from functools import reduce


class CSVExportStatus(Enum):
    PENDING = 1
    PROCESSING = 2
    SUCCESS = 3
    FAILURE = 4


def get_csv_status(status, data):
    match status:
        case CSVExportStatus.PENDING:
            return (
                "Pending...",
                list(map(lambda x: list(map(lambda y: str(y), x)), data)),
            )
        case CSVExportStatus.PROCESSING:
            return (
                "Processing...",
                "\n".join(
                    map(lambda x: reduce(lambda a, b: str(a) + "," + str(b), x), data),
                ),
            )
        case CSVExportStatus.SUCCESS:
            return ("Success!", data)
        case CSVExportStatus.FAILURE:
            return (
                "Unknown error, retrying...",
                "\n".join(
                    map(lambda x: reduce(lambda a, b: str(a) + "," + str(b), x), data),
                ),
            )
        case _:
            raise Exception("unknown export status")
