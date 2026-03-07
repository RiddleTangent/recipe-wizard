#!/usr/bin/env python3
"""
Recipe Wizard - AI-Powered Recipe Generator
Generate delicious recipes from the ingredients you have!
"""

import argparse
import json
import os
import sys
from typing import List, Dict, Any

# Try to import OpenAI, but fall back to a simple template-based generator if not available
try:
    from openai import OpenAI
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False

class RecipeWizard:
    def __init__(self, openai_api_key: str = None):
        self.openai_api_key = openai_api_key or os.environ.get("OPENAI_API_KEY")
        self.client = OpenAI(api_key=self.openai_api_key) if self.openai_api_key and HAS_OPENAI else None

    def generate_recipe_template(self, ingredients: List[str], cuisine: str = "any", diet: str = "any") -> Dict[str, Any]:
        """Generate a recipe using a template-based approach (fallback if no OpenAI)"""
        ingredient_list = ", ".join(ingredients)
        
        # Simple recipe templates
        recipes = [
            {
                "name": f"{ingredients[0].title()} Stir-Fry",
                "ingredients": ingredients + ["oil", "salt", "pepper", "garlic"],
                "instructions": [
                    f"Chop all {ingredient_list} into bite-sized pieces.",
                    "Heat oil in a pan over medium heat.",
                    "Add garlic and sauté for 30 seconds.",
                    "Add the hardest vegetables first and cook for 3-5 minutes.",
                    "Add the remaining ingredients and cook until tender.",
                    "Season with salt and pepper to taste.",
                    "Serve hot and enjoy!"
                ],
                "cuisine": "Asian",
                "diet": "vegetarian" if all(not i.lower() in ["meat", "chicken", "fish", "beef", "pork"] for i in ingredients) else "any",
                "prep_time": 15,
                "cook_time": 20,
                "servings": 4
            },
            {
                "name": f"Creamy {ingredients[0].title()} Pasta",
                "ingredients": ingredients + ["pasta", "cream", "parmesan cheese", "butter", "garlic"],
                "instructions": [
                    "Cook pasta according to package directions.",
                    "While pasta cooks, melt butter in a large skillet over medium heat.",
                    "Add garlic and cook for 1 minute.",
                    f"Add {ingredient_list} and cook until tender.",
                    "Pour in cream and simmer for 5 minutes.",
                    "Drain pasta and add to the skillet.",
                    "Toss to combine, add parmesan cheese.",
                    "Serve immediately!"
                ],
                "cuisine": "Italian",
                "diet": "vegetarian" if all(not i.lower() in ["meat", "chicken", "fish", "beef", "pork"] for i in ingredients) else "any",
                "prep_time": 10,
                "cook_time": 25,
                "servings": 4
            },
            {
                "name": f"{ingredients[0].title()} Salad",
                "ingredients": ingredients + ["lettuce", "tomato", "olive oil", "vinegar", "salt", "pepper"],
                "instructions": [
                    "Wash and chop all vegetables.",
                    "Combine {ingredient_list} in a large bowl.",
                    "Add lettuce and tomato.",
                    "Whisk together olive oil, vinegar, salt, and pepper.",
                    "Pour dressing over salad and toss.",
                    "Serve immediately!"
                ],
                "cuisine": "Mediterranean",
                "diet": "vegan" if all(not i.lower() in ["meat", "chicken", "fish", "beef", "pork", "egg", "cheese", "milk"] for i in ingredients) else "vegetarian",
                "prep_time": 15,
                "cook_time": 0,
                "servings": 2
            }
        ]
        
        # Pick a recipe based on the number of ingredients
        return recipes[len(ingredients) % len(recipes)]

    def generate_recipe_openai(self, ingredients: List[str], cuisine: str = "any", diet: str = "any") -> Dict[str, Any]:
        """Generate a recipe using OpenAI API"""
        if not self.client:
            return self.generate_recipe_template(ingredients, cuisine, diet)
        
        ingredient_list = ", ".join(ingredients)
        
        prompt = f"""
Generate a delicious recipe using the following ingredients: {ingredient_list}

Cuisine preference: {cuisine}
Dietary restrictions: {diet}

Please return the recipe in JSON format with the following structure:
{{
    "name": "Recipe Name",
    "ingredients": ["ingredient1", "ingredient2", ...],
    "instructions": ["step 1", "step 2", ...],
    "cuisine": "Cuisine Type",
    "diet": "Dietary Type (vegetarian, vegan, gluten-free, etc.)",
    "prep_time": 30,
    "cook_time": 45,
    "servings": 4
}}

Make sure the recipe is practical and uses the ingredients provided. You can add a few common pantry items if needed.
"""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a professional chef and recipe creator."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            # Parse the JSON response
            recipe_text = response.choices[0].message.content.strip()
            # Find JSON in the response (in case there's extra text)
            import re
            json_match = re.search(r'\{[\s\S]*\}', recipe_text)
            if json_match:
                return json.loads(json_match.group())
            else:
                return json.loads(recipe_text)
                
        except Exception as e:
            print(f"Error using OpenAI: {e}, falling back to template", file=sys.stderr)
            return self.generate_recipe_template(ingredients, cuisine, diet)

    def generate_recipe(self, ingredients: List[str], cuisine: str = "any", diet: str = "any") -> Dict[str, Any]:
        """Generate a recipe using the best available method"""
        if self.client:
            return self.generate_recipe_openai(ingredients, cuisine, diet)
        else:
            return self.generate_recipe_template(ingredients, cuisine, diet)

    def print_recipe(self, recipe: Dict[str, Any]):
        """Print a recipe in a human-readable format"""
        print("\n" + "="*60)
        print(f"🍳 {recipe['name']}")
        print("="*60)
        print(f"\n🥘 Cuisine: {recipe['cuisine']}")
        print(f"🥗 Diet: {recipe['diet']}")
        print(f"⏱️ Prep Time: {recipe['prep_time']} minutes")
        print(f"🍳 Cook Time: {recipe['cook_time']} minutes")
        print(f"👥 Servings: {recipe['servings']}")
        
        print("\n📝 Ingredients:")
        for i, ingredient in enumerate(recipe['ingredients'], 1):
            print(f"  {i}. {ingredient}")
        
        print("\n👩‍🍳 Instructions:")
        for i, step in enumerate(recipe['instructions'], 1):
            print(f"  {i}. {step}")
        
        print("\n" + "="*60)
        print("Enjoy your meal! 😋")
        print("="*60 + "\n")

    def save_recipe(self, recipe: Dict[str, Any], filename: str = None):
        """Save a recipe to a JSON file"""
        if not filename:
            filename = f"{recipe['name'].lower().replace(' ', '_')}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(recipe, f, indent=2, ensure_ascii=False)
        
        print(f"Recipe saved to {filename}")

def main():
    parser = argparse.ArgumentParser(description="Recipe Wizard - AI-Powered Recipe Generator")
    parser.add_argument("ingredients", nargs="+", help="Ingredients you have (separate by spaces)")
    parser.add_argument("--cuisine", default="any", help="Cuisine preference (e.g., Italian, Asian, Mexican)")
    parser.add_argument("--diet", default="any", help="Dietary restrictions (e.g., vegetarian, vegan, gluten-free)")
    parser.add_argument("--save", action="store_true", help="Save the recipe to a file")
    parser.add_argument("--api-key", help="OpenAI API key (can also set OPENAI_API_KEY environment variable)")
    
    args = parser.parse_args()
    
    wizard = RecipeWizard(openai_api_key=args.api_key)
    
    print(f"🧙‍♂️ Recipe Wizard is conjuring up a recipe with: {', '.join(args.ingredients)}...")
    
    recipe = wizard.generate_recipe(args.ingredients, cuisine=args.cuisine, diet=args.diet)
    
    wizard.print_recipe(recipe)
    
    if args.save:
        wizard.save_recipe(recipe)

if __name__ == "__main__":
    main()
