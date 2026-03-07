# 🧙‍♂️ Recipe Wizard

AI-Powered Recipe Generator - Turn your ingredients into delicious recipes!

## Features

- 🍳 Generate recipes from the ingredients you have
- 🤖 AI-powered recipe generation (OpenAI API support)
- 📝 Template-based fallback if no API key
- 💾 Save recipes to JSON files
- 🥘 Cuisine and dietary preference support

## Installation

### Prerequisites

- Python 3.7+
- OpenAI API key (optional, for AI-powered recipes)

### Steps

1. Clone or download this repository

```bash
cd recipe-wizard
```

2. Install dependencies (optional, for OpenAI support)

```bash
pip install openai
```

3. Set your OpenAI API key (optional)

```bash
export OPENAI_API_KEY="your-api-key-here"
```

## Usage

### Basic Usage

```bash
python recipe_wizard.py chicken rice vegetables
```

### With Cuisine Preference

```bash
python recipe_wizard.py pasta tomatoes cheese --cuisine Italian
```

### With Dietary Restrictions

```bash
python recipe_wizard.py beans spinach rice --diet vegan
```

### Save Recipe to File

```bash
python recipe_wizard.py eggs bacon eggs --save
```

### With API Key

```bash
python recipe_wizard.py shrimp garlic pasta --api-key "your-api-key-here
```

## Examples

### Example 1: Simple Stir-Fry

```bash
python recipe_wizard.py chicken broccoli carrots soy sauce
```

### Example 2: Italian Dish

```bash
python recipe_wizard.py pasta tomatoes basil garlic --cuisine Italian
```

### Example 3: Vegan Salad

```bash
python recipe_wizard.py lettuce tomatoes cucumber olive oil --diet vegan
```

## How It Works

1. You provide the ingredients you have
2. Recipe Wizard either:
   - Uses OpenAI API to generate a custom recipe (if API key available)
   - Falls back to template-based recipes (no API key needed)
3. You get a complete recipe with ingredients and instructions
4. Save it for later if you want!

## Project Structure

```
recipe-wizard/
├── recipe_wizard.py    # Main application
├── README.md           # This file
├── LICENSE             # Apache-2.0 License
└── .gitignore         # Git ignore file
```

## License

[Apache-2.0 © 2026 老谭

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## About the Recipe Wizard! 🧙‍♂️🍳
