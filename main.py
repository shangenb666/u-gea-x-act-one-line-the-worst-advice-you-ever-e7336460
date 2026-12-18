"""The Worst Advice You Ever Followed entry.

Quoted advice, exact rent money, and the already-paid cost:
one coffee left, deposit kept by the landlord.
The entry text below is printed verbatim.
"""

ENTRY = "'Buy the dip': I put my $4,200 rent into Luna at $38; by Friday it bought one gas-station coffee, and my landlord kept the deposit."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
