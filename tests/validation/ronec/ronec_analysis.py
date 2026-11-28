from datasets import load_dataset

from tests.validation.index import PipelineType
from tests.validation.ronec.ronec_spacy_timespan import RonecSpacyOutputFile
from tests.validation.ronec.ronec_types import Ronec


def _read_raw_timexes(dataset_type: str):
    ronec = load_dataset("ronec")
    dataset = ronec[dataset_type]
    timexes = set()

    for i, item in enumerate(dataset):
        ronec_entry = Ronec(ronec, dataset_type, item)

        for timespan in ronec_entry.timespans:
            timexes.add(timespan.text)

    return list(timexes)


def _read_prepared_timexes(dataset_type: str, pipeline_type: PipelineType=PipelineType.TENS):
    filename = dataset_type

    if pipeline_type == PipelineType.HEIDELTIME:
        filename += "_heideltime"

    if pipeline_type == PipelineType.SPACY:
        filename += "_raw"

    with open(
        RonecSpacyOutputFile.get_output_path(filename), "r", encoding="utf-8"
    ) as csv_file:
        raw_content = csv_file.read().split("\n")
        content = [
            value.split("|")[2]
            for i, value in enumerate(raw_content)
            if i > 0  # skip the header
            and len(value) > 0
        ]
        return content


def count_missing_ronec(dataset_type: str, pipeline_type: PipelineType=PipelineType.TENS):
    raw_timexes = _read_raw_timexes(dataset_type)
    prepared_timexes = _read_prepared_timexes(dataset_type, pipeline_type)

    count = 0
    for timex in raw_timexes:
        if timex not in prepared_timexes:
            count += 1

    print(f"Missing {dataset_type} {pipeline_type.value}: {count}")


if __name__ == "__main__":
    count_missing_ronec("validation", PipelineType.HEIDELTIME)
    count_missing_ronec("validation", PipelineType.SPACY)
    count_missing_ronec("validation", PipelineType.TENS)

    # count_missing_ronec("test", PipelineType.HEIDELTIME)
    # count_missing_ronec("test", PipelineType.SPACY)
    # count_missing_ronec("test", PipelineType.TENS)
