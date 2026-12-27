# Entry: Kitchen Perfumery, an original inspired-by Black Opium recipe.
import os

ENTRY = (
    "After-Dark Kitchen Perfume (original, inspired by coffee-vanilla florals): "
    "70g perfumer's alcohol, 6g coffee absolute diluted 10% in alcohol, "
    "4g oil-free vanilla extract, 2g jasmine sambac absolute 10%, "
    "1.5g orange blossom absolute 10%, 1g skin-safe pear fragrance oil "
    "(IFRA-compliant), 0.3g pink pepper essential oil, 1.2g patchouli "
    "essential oil, 1g cedarwood essential oil, 13g distilled water. "
    "Add the oils and extracts to the alcohol in a clean glass bottle, swirl, "
    "and rest 48 hours in the dark. Add the water slowly, shake gently, then "
    "macerate 14 days away from light, shaking daily. Chill 24 hours, "
    "paper-filter into a spray bottle, and rest 3 more days before wearing. "
    "Patch-test on the inner elbow for 24 hours first; avoid eyes, broken "
    "skin, and sunlight on sprayed skin, and stop use if irritation occurs. "
    "Flammable: keep away from flame, heat, and children."
)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)  # also shown on stdout
