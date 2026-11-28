from tests.validation.index import PipelineType
from tests.validation.inp.inp_spacy_timespan import InpSpacyOutputFile, InpInputFile


def _read_raw_timexes(dataset_type: str):
    raw_content = InpInputFile.read_file(dataset_type)
    content = [
        value.split("|")[0]
        for i, value in enumerate(raw_content)
        if i > 0  # skip the header
    ]
    return content


def _read_prepared_timexes(dataset_type: str, pipeline_type: PipelineType=PipelineType.TENS):
    filename = dataset_type

    if pipeline_type == PipelineType.HEIDELTIME:
        filename += "_heideltime"

    if pipeline_type == PipelineType.SPACY:
        filename += "_raw"

    with open(
        InpSpacyOutputFile.get_output_path(filename), "r", encoding="utf-8"
    ) as csv_file:
        raw_content = csv_file.read().split("\n")
        content = [
            value.split("|")[0]
            for i, value in enumerate(raw_content)
            if i > 0  # skip the header
            and len(value) > 0
        ]
        return content


def count_missing_inp(pipeline_type: PipelineType=PipelineType.TENS):
    raw_timexes = _read_raw_timexes("unique")
    prepared_timexes = _read_prepared_timexes("unique", pipeline_type)

    count = 0
    for timex in raw_timexes:
        if timex not in prepared_timexes:
            count += 1

    print(f"Missing INP {pipeline_type.value}: {count}")


if __name__ == "__main__":
    count_missing_inp(PipelineType.HEIDELTIME)
    count_missing_inp(PipelineType.SPACY)
    count_missing_inp(PipelineType.TENS)
