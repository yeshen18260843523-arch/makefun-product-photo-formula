"""The Product Photo Prompt Formula — make.fun entry.

Writes the formula entry to /output/entry.txt when /output exists,
otherwise to ./entry.txt, with no trailing newline.
"""

import os

SENTENCE = (
    "FORMULA: Studio photo of [product] on [surface], [background colour] "
    "seamless backdrop, shot at [angle] with [lens], [lighting: softbox "
    "direction + fill], [shadow/reflection], [style/mood], ultra-sharp "
    "label, true colours, no hands, no text. EXAMPLE: Studio photo of a "
    "matte-black travel mug on wet slate, warm-grey seamless backdrop, "
    "three-quarter hero angle with 85mm lens, large softbox camera-left "
    "plus white fill card right, soft contact shadow, premium minimal "
    "mood, ultra-sharp logo, true colours, no hands, no text."
)


def validate(sentence):
    if not sentence:
        raise ValueError("entry must not be empty")
    if "\n" in sentence or "\r" in sentence or "\t" in sentence:
        raise ValueError("entry must be a single line without tabs")
    for char in sentence:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("entry must not contain control characters")
    if len(sentence.split()) >= 120:
        raise ValueError("entry must be under 120 words")
    if not sentence.startswith("FORMULA:"):
        raise ValueError('entry must start with "FORMULA:"')
    if "EXAMPLE:" not in sentence:
        raise ValueError('entry must contain "EXAMPLE:"')
    return sentence


def main():
    entry = validate(SENTENCE)
    if os.path.isdir("/output"):
        output_path = "/output/entry.txt"
    else:
        output_path = "./entry.txt"
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
