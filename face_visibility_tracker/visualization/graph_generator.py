import matplotlib.pyplot as plt


class GraphGenerator:

    @staticmethod
    def generate_visibility_graph(
        visibility_data,
        output_file
    ):

        plt.figure(figsize=(8, 4))

        plt.plot(
            visibility_data
        )

        plt.title(
            "Visibility Trend"
        )

        plt.xlabel(
            "Time Samples"
        )

        plt.ylabel(
            "Visibility %"
        )

        plt.grid(True)

        plt.savefig(
            output_file
        )

        plt.close()

    @staticmethod
    def generate_attention_graph(
        attention_data,
        output_file
    ):

        plt.figure(figsize=(8, 4))

        plt.plot(
            attention_data
        )

        plt.title(
            "Attention Trend"
        )

        plt.xlabel(
            "Time Samples"
        )

        plt.ylabel(
            "Attention %"
        )

        plt.grid(True)

        plt.savefig(
            output_file
        )

        plt.close()