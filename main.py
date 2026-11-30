"""Donut Duel entry: writes a complete 1 kg high-protein donut recipe to /output/entry.txt."""

import os

LINE = (
    "High-Protein Donuts - 1 kg flour, makes about 30. "
    "Flour 1 kg high-protein; instant yeast 14 g; sugar 120 g; salt 10 g; "
    "eggs 4 (about 200 g); warm milk 480 ml; soft butter 80 g. "
    "Mix flour, yeast, sugar and salt. Add eggs and milk, knead 8 minutes, "
    "work in butter, knead 5 more minutes until smooth and elastic. Rest 15 minutes. "
    "Proof 60 minutes until doubled. Roll to 1.5 cm, cut rings, proof 30 minutes until puffy. "
    "Fry in neutral oil at 175 C, 60 to 90 seconds a side, in batches of 4-5, until deep golden. Drain on a wire rack. "
    "Glaze 1, vanilla: 200 g icing sugar, 60 ml milk, 1 tsp vanilla. "
    "Glaze 2, chocolate: 150 g dark chocolate, 40 g butter, 2 tbsp cream, melted together. "
    "Tips: keep oil at 175 C - cooler oil soaks in and turns greasy, hotter oil browns the "
    "outside before the middle cooks. Do the poke test before frying: dough that springs back "
    "slowly is ready, dough that collapses is over-proofed. Cool on a rack, never on paper, "
    "and glaze while warm so the crumb stays soft."
)


def main():
    assert 1 <= len(LINE) <= 1000, "entry must be 1-1000 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
