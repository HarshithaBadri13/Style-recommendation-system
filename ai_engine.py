"""AI outfit recommendation engine for Styliosenz.ai."""

from typing import Dict, List


_OCCASION_OUTFITS: Dict[str, Dict[str, List[str]]] = {
    "casual": {
        "outfit": ["Relaxed linen shirt & tailored chinos", "Oversized denim jacket over a crisp tee", "Flowy midi sundress with belt"],
        "footwear": ["White leather sneakers", "Suede loafers", "Strappy flat sandals"],
        "accessories": ["Minimalist watch", "Tortoiseshell sunglasses", "Layered gold chain"],
    },
    "party": {
        "outfit": ["Sequin slip dress", "Velvet blazer & tailored trousers", "Satin wrap co-ord set"],
        "footwear": ["Metallic strappy heels", "Pointed-toe Chelsea boots", "Block-heel mules"],
        "accessories": ["Statement drop earrings", "Metallic clutch", "Stacked rings"],
    },
    "office": {
        "outfit": ["Structured double-breasted blazer & trousers", "Silk blouse with high-waist pencil skirt", "Crisp poplin shirt & pleated slacks"],
        "footwear": ["Classic leather pumps", "Polished Oxford shoes", "Kitten-heel slingbacks"],
        "accessories": ["Steel dress watch", "Pearl or stud earrings", "Structured leather tote"],
    },
    "traditional": {
        "outfit": ["Embroidered Anarkali kurta set", "Silk Nehru jacket over kurta pyjama", "Handloom drape saree with contrast blouse"],
        "footwear": ["Embellished juttis", "Handcrafted mojris", "Metallic wedge heels"],
        "accessories": ["Kundan jhumka earrings", "Ethnic cuff bracelet", "Embroidered potli bag"],
    },
}


def generate_outfit(occasion: str, color: str, style: str) -> Dict[str, object]:
    """Return a structured outfit recommendation for the given occasion, color, and style."""
    occ_key = (occasion or "casual").strip().lower()
    if occ_key not in _OCCASION_OUTFITS:
        occ_key = "casual"

    palette_color = (color or "neutral").strip()
    style_note = (style or "modern").strip()
    picks = _OCCASION_OUTFITS[occ_key]

    return {
        "occasion": occ_key,
        "color": palette_color,
        "style": style_note,
        "primary_outfit": picks["outfit"][0],
        "outfit_options": picks["outfit"],
        "footwear": picks["footwear"][0],
        "accessories": picks["accessories"],
        "styling_tip": (
            f"Pair {palette_color} tones in a {style_note} silhouette "
            f"with {picks['footwear'][0].lower()} for an effortless {occ_key} look."
        ),
    }
