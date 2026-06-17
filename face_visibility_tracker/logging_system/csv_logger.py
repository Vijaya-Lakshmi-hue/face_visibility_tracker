import csv


class CSVLogger:

    def __init__(self, filename):

        self.file = open(
            filename,
            "w",
            newline=""
        )

        self.writer = csv.writer(
            self.file
        )

        self.writer.writerow(
            ["timestamp", "status"]
        )

    def log(
        self,
        timestamp,
        status
    ):

        self.writer.writerow(
            [timestamp, status]
        )

    def close(self):

        self.file.close()