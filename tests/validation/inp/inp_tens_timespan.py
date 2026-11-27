import os

from spacy.tokens import Span, Doc

from tests.validation.inp.inp_spacy_timespan import InpSpacyOutputFile


class InpTensOutputFile(InpSpacyOutputFile):
    @staticmethod
    def write_header(filename: str) -> None:
        path = InpSpacyOutputFile.get_output_path(filename)
        os.makedirs(os.path.dirname(path), exist_ok=True)

        with open(path, "w", encoding="utf-8") as csv_file:
            entry = "|".join(
                [
                    "input value",
                    "prepared value",
                    "label",
                ]
            )
            csv_file.write(entry + "\n")

    @staticmethod
    def write_entity_entries(filename: str, doc: Doc, entity: Span, gateway=None):
        InpTensOutputFile.write_timespan_entry(filename, doc.text, entity.text, entity.label_, gateway)

    @staticmethod
    def write_timespan_entry(
        filename: str,
        doc_text: str,
        entity_text: str,
        entity_label: str=None,
        gateway=None,
    ):
        with open(
            InpSpacyOutputFile.get_output_path(filename), "a", encoding="utf-8"
        ) as csv_file:
            entry = "|".join(
                [
                    doc_text,
                    entity_text,
                    entity_label,
                ]
            )
            csv_file.write(entry + "\n")
