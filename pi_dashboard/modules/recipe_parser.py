import requests
from bs4 import BeautifulSoup
from dataclasses import dataclass
from typing import List, Optional
import io
from PIL import Image

@dataclass
class RecipeData:
    title: str
    image_data: Optional[bytes] # Raw bytes for Pillow
    ingredients: List[str]
    steps: List[str]

class RecipeParser:
    @staticmethod
    def parse_url(url: str) -> RecipeData:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')

            # --- Title Extraction ---
            title = "Unknown Recipe"
            if soup.title:
                title = soup.title.string.split('|')[0].strip()

            # Try specific metadata first (OpenGraph)
            og_title = soup.find("meta", property="og:title")
            if og_title:
                title = og_title["content"]

            # --- Image Extraction ---
            image_url = None
            og_image = soup.find("meta", property="og:image")
            if og_image:
                image_url = og_image["content"]

            # Fallback: Find first large image
            if not image_url:
                images = soup.find_all('img')
                # Naive heuristic: pick the one with 'recipe' in alt or class, or just the largest?
                # For now, rely on OG tags which most recipe sites have.

            image_data = None
            if image_url:
                try:
                    img_resp = requests.get(image_url, headers=headers, timeout=5)
                    if img_resp.status_code == 200:
                        image_data = img_resp.content
                except:
                    pass # Image load failed, ignore

            # --- Ingredients Extraction ---
            ingredients = []

            # Common patterns for ingredients
            # JSON-LD is best but parsing it is complex. Let's do heuristic HTML scraping first.
            # Look for <ul> with class containing "ingredient"
            ing_lists = soup.find_all("ul", class_=lambda x: x and "ingredient" in x.lower())
            if not ing_lists:
                 # Fallback: look for ANY ul inside a div with "ingredients" class/id
                 containers = soup.find_all(lambda tag: tag.name in ['div', 'section'] and tag.get('class') and any('ingredient' in c.lower() for c in tag.get('class')))
                 for c in containers:
                     ing_lists.extend(c.find_all("ul"))

            for ul in ing_lists:
                for li in ul.find_all("li"):
                    text = li.get_text(" ", strip=True)
                    if text:
                        ingredients.append(text)

            # --- Steps Extraction ---
            steps = []
            # Look for <ol> with class containing "instruction", "direction", "step"
            step_lists = soup.find_all("ol", class_=lambda x: x and any(k in x.lower() for k in ["instruction", "direction", "step"]))
            if not step_lists:
                 containers = soup.find_all(lambda tag: tag.name in ['div', 'section'] and tag.get('class') and any(k in c.lower() for c in tag.get('class') for k in ["instruction", "direction"]))
                 for c in containers:
                     step_lists.extend(c.find_all("ol"))

            for ol in step_lists:
                for li in ol.find_all("li"):
                    text = li.get_text(" ", strip=True)
                    if text:
                        steps.append(text)

            # Clean up duplicates or empty lists
            # If standard heuristic fails, we might just grab all text (Option A fallback)
            # But let's return what we found.

            return RecipeData(title=title, image_data=image_data, ingredients=ingredients, steps=steps)

        except Exception as e:
            return RecipeData(title=f"Error: {str(e)}", image_data=None, ingredients=[], steps=[])
