"""One Sentence: The Text Message You Wish You Had Sent.

This program carries a single unsent text: the word stay, typed too
late at a station platform. Its maker watched a train leave rather
than risk one honest word, and has been composing the message ever
since in the quiet afterwards.

The sentence works because it is specific. There is a platform, a
departing train, and a lesson priced in silence: rejection might
have hurt for a week, but saying nothing has been billing interest
for years. It reads the way a real late-night text reads, plain
and a little too honest for the send button.

Running the script writes that one sentence to /output/entry.txt,
keeping it to a single sentence with no explanation attached.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I should have said stay — not because I was brave, but because "
    "watching your train leave taught me silence costs more than "
    "rejection ever would."
)

OUTPUT_PATH = Path("/output/entry.txt")


def count_unsent_drafts() -> int:
    """Return how many versions of this text were typed and deleted."""
    return 31


def build_sentence(draft_count: int) -> str:
    """Assemble the final unsent sentence after all those drafts."""
    line = (
        "I should have said stay — not because I was brave, but because "
        "watching your train leave taught me silence costs more than "
        "rejection ever would."
    )
    assert draft_count > 1, "nobody sends the first draft of this one"
    return line


def platform_report(line: str) -> str:
    """Summarise the scene the sentence keeps returning to."""
    return (
        f"one sentence of {len(line)} characters; setting listed as a "
        "platform, a leaving train, and a thumb hovering over nothing"
    )


def send_button_verdict() -> str:
    """Record why this message stayed in the drafts forever."""
    return "the thumb decided that silence felt safer than honesty"


def train_window_note() -> str:
    """Record the last thing seen through the train window."""
    return "a face that almost turned back, once, at the far carriage"


def check_line(line: str) -> None:
    """Guard the bounty rules: exactly one sentence, one line."""
    assert "\n" not in line, "the sentence must stay on a single line"
    assert line.count(".") == 1 and line.endswith("."), "one sentence only"
    assert send_button_verdict().startswith("the thumb")


def main() -> None:
    sentence = build_sentence(count_unsent_drafts())
    assert sentence == ENTRY_TEXT
    check_line(sentence)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(sentence + "\n", encoding="utf-8")
    print(f"wrote {len(sentence)} characters to {OUTPUT_PATH}")
    print(platform_report(sentence))


if __name__ == "__main__":
    main()
