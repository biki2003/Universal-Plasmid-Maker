from Bio import SeqIO


def read_fasta(filepath):
    """
    Reads a FASTA file and returns sequence as string.
    """
    for record in SeqIO.parse(filepath, "fasta"):
        return str(record.seq).upper()


def read_design_file(filepath):
    """
    Reads design file and returns list of requested feature names.
    """
    features = []

    with open(filepath, "r") as f:
        for line in f:
            line = line.strip()

            if line and not line.startswith("*"):
                parts = line.split(",")
                feature_name = parts[0].strip()
                features.append(feature_name)

    return features


def read_markers_file(filepath):
    """
    Extract simple marker names from formatted markers.tab file.
    """
    marker_dict = {}

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            if not line or "|" not in line:
                continue

            parts = [p.strip() for p in line.split("|")]

            if len(parts) > 2:
                short_name = parts[2]

                if short_name:
                    marker_dict[short_name] = line

    return marker_dict


def validate_design_features(design_features, marker_dict):
    """
    Smart matching removing suffixes.
    """

    valid_features = []
    invalid_features = []

    normalized_marker_keys = {
        k.lower(): k for k in marker_dict.keys()
    }

    for feature in design_features:

        clean_feature = (
            feature.lower()
            .replace("_site", "")
            .replace("_gene", "")
            .replace("_alpha", "")
        )

        if clean_feature in normalized_marker_keys:
            valid_features.append(feature)
        else:
            invalid_features.append(feature)

    return valid_features, invalid_features
