import json


class JSONReporter:

    @staticmethod
    def save(
        report,
        filename
    ):

        with open(
            filename,
            "w"
        ) as file:

            json.dump(
                report,
                file,
                indent=4
            )