import os

from utils import read_fasta
from ori_finder import find_ori_gc_skew
from plasmid_builder import construct_plasmid


def test_ori_detection():
    """
    Test whether ORI detection returns valid region.
    """
    sequence = read_fasta("pUC19.fa")

    ori_seq, position = find_ori_gc_skew(sequence)

    assert len(ori_seq) == 500, "ORI length should be 500 bp"
    assert 0 <= position <= len(sequence), "ORI position out of range"

    print("✔ ORI detection test passed")


def test_ecori_removal():
    """
    Test whether EcoRI site is removed in final plasmid.
    """
    sequence = read_fasta("pUC19.fa")

    ori_seq, position = find_ori_gc_skew(sequence)

    final_plasmid = construct_plasmid(
        sequence,
        ori_seq,
        position
    )

    assert "GAATTC" not in final_plasmid, "EcoRI site still present!"

    print("✔ EcoRI removal test passed")


def test_output_file_creation():
    """
    Test whether Output.Fa is created properly.
    """
    assert os.path.exists("Output.Fa"), "Output.Fa not found!"

    output_seq = read_fasta("Output.Fa")

    assert len(output_seq) > 0, "Output sequence is empty!"

    print("✔ Output file test passed")


if __name__ == "__main__":

    print("\n--- Running Automated Tests ---\n")

    test_ori_detection()
    test_ecori_removal()
    test_output_file_creation()

    print("\nAll tests passed successfully!\n")
