"""The Whole Poster: Shop Window Stories entry."""

import os

TEXT = 'Poster No. 047, taped inside the window of Chen\'s Noodle Repair Shop (we fix noodles, not machines): "BROKEN NOODLES? BRING THEM AT 7:12. WE RE-TIE, RE-BOIL, AND RETURN THEM BY 7:19. ONE BOWL, 9 YUAN. IF YOUR NOODLES BREAK AGAIN BEFORE NOON, THE SECOND REPAIR IS FREE AND WE APOLOGIZE TO THE BOWL." Below the text, a hand-drawn noodle wears a tiny bandage and gives a thumbs-up. At 8:03 the owner, Mrs. Chen, was shown two anonymous posters. She pointed at this one and said, "The other poster promises perfection. Mine promises a refund and an apology. Customers trust the apology." By 9:40, three office workers had brought in takeout noodles from across the street, not because they were broken, but because they wanted to see if the 7-minute promise was real. It was. Code: NOODLE-047.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
