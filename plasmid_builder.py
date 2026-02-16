def remove_restriction_site(sequence, site_sequence):
    """
    Removes all occurrences of a restriction site.
    """
    count = 0

    while site_sequence in sequence:
        sequence = sequence.replace(site_sequence, "")
        count += 1

    return sequence, count


def replace_ori_region(sequence, old_ori_position, window_size, new_ori):
    """
    Replaces original ORI region with newly detected ORI.
    """

    start = max(0, old_ori_position - window_size // 2)
    end = min(len(sequence), old_ori_position + window_size // 2)

    # Remove old ORI region
    backbone_without_ori = sequence[:start] + sequence[end:]

    # Insert new ORI at same position
    new_sequence = sequence[:start] + new_ori + sequence[end:]

    return new_sequence


def construct_plasmid(sequence, ori_sequence, ori_position):
    """
    Clean plasmid reconstruction:
    - Remove EcoRI
    - Replace original ORI with detected ORI
    """

    print("\n--- Constructing Clean Universal Plasmid ---")

    # Step 1: Remove EcoRI
    ecoRI_site = "GAATTC"
    backbone, removal_count = remove_restriction_site(sequence, ecoRI_site)

    print(f"EcoRI sites removed: {removal_count}")

    # Step 2: Replace original ORI region
    final_plasmid = replace_ori_region(
        backbone,
        ori_position,
        window_size=500,
        new_ori=ori_sequence
    )

    print("Original ORI region replaced with detected ORI.")

    return final_plasmid
