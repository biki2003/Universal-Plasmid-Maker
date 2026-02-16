from utils import (
    read_fasta,
    read_design_file,
    read_markers_file,
    validate_design_features
)
from ori_finder import find_ori_gc_skew
from plasmid_builder import construct_plasmid


def main():

    print("\n--- UNIVERSAL PLASMID MAKER ---\n")

    # Step 1: Read genome
    sequence = read_fasta("pUC19.fa")
    print("Genome length:", len(sequence))

    # Step 2: Read design file
    design_features = read_design_file("Design_pUC19.txt")
    print("\nRequested design features:")
    print(design_features)

    # Step 3: Read markers
    marker_dict = read_markers_file("markers.tab")

    # Step 4: Validate design
    valid_features, invalid_features = validate_design_features(
        design_features,
        marker_dict
    )

    print("\nValid features:")
    print(valid_features)

    if invalid_features:
        print("\nWarning: Invalid features found:")
        print(invalid_features)

    # Step 5: Detect ORI
    ori_seq, ori_position = find_ori_gc_skew(sequence)

    print("\nDetected ORI position:", ori_position)
    print("ORI length:", len(ori_seq))

    # Step 6: Construct clean plasmid
    final_plasmid = construct_plasmid(
        sequence,
        ori_seq,
        ori_position
    )

    print("Final plasmid length:", len(final_plasmid))

    # Step 7: Write Output.Fa
    with open("Output.Fa", "w") as f:
        f.write(">Universal_Plasmid\n")

        for i in range(0, len(final_plasmid), 70):
            f.write(final_plasmid[i:i+70] + "\n")

    print("\nOutput written to Output.Fa")
    print("\n--- Research-Grade Construction Complete ---\n")


if __name__ == "__main__":
    main()
