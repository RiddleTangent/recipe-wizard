from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Sample recipe database
recipes = [
    {
        "name": "番茄炒蛋",
        "ingredients": ["番茄", "鸡蛋", "盐", "糖", "油"],
        "instructions": [
            "1. 番茄洗净切块，鸡蛋打散加少许盐",
            "2. 热锅凉油，倒入蛋液炒熟盛出",
            "3. 锅中再加油，放入番茄翻炒出汁",
            "4. 加入炒好的鸡蛋，加盐和糖调味",
            "5. 翻炒均匀即可出锅"
        ],
        "time": "15分钟",
        "difficulty": "简单"
    },
    {
        "name": "蛋炒饭",
        "ingredients": ["米饭", "鸡蛋", "胡萝卜", "青豆", "盐", "油", "酱油"],
        "instructions": [
            "1. 胡萝卜切丁，鸡蛋打散",
            "2. 热锅凉油，倒入蛋液炒熟盛出",
            "3. 锅中加油，放入胡萝卜丁和青豆翻炒",
            "4. 加入米饭翻炒均匀",
            "5. 加入炒好的鸡蛋，加盐和酱油调味",
            "6. 翻炒至米饭粒粒分明即可"
        ],
        "time": "20分钟",
        "difficulty": "简单"
    },
    {
        "name": "酸辣土豆丝",
        "ingredients": ["土豆", "干辣椒", "花椒", "醋", "盐", "油", "葱花"],
        "instructions": [
            "1. 土豆去皮切丝，用清水浸泡去淀粉",
            "2. 热锅凉油，放入花椒和干辣椒爆香",
            "3. 捞出花椒，放入土豆丝大火翻炒",
            "4. 加入醋和盐调味，翻炒均匀",
            "5. 撒上葱花即可出锅"
        ],
        "time": "15分钟",
        "difficulty": "简单"
    },
    {
        "name": "红烧肉",
        "ingredients": ["五花肉", "酱油", "冰糖", "料酒", "姜片", "葱段", "八角"],
        "instructions": [
            "1. 五花肉切块，冷水下锅焯水去血沫",
            "2. 锅中加油，放入冰糖小火炒出糖色",
            "3. 放入五花肉翻炒上色",
            "4. 加入姜片、葱段、八角、料酒和酱油",
            "5. 加入热水没过肉，大火烧开后转小火炖1小时",
            "6. 大火收汁即可"
        ],
        "time": "1小时30分钟",
        "difficulty": "中等"
    },
    {
        "name": "蒜蓉西兰花",
        "ingredients": ["西兰花", "大蒜", "盐", "油", "蚝油"],
        "instructions": [
            "1. 西兰花切小朵，洗净沥干",
            "2. 大蒜切末",
            "3. 热锅凉油，放入蒜末爆香",
            "4. 加入西兰花翻炒",
            "5. 加入盐和蚝油调味，翻炒均匀即可"
        ],
        "time": "10分钟",
        "difficulty": "简单"
    }
]

def find_recipes(available_ingredients):
    """Find recipes that can be made with available ingredients"""
    available = set(ing.lower() for ing in available_ingredients)
    matching = []
    
    for recipe in recipes:
        recipe_ingredients = set(ing.lower() for ing in recipe["ingredients"])
        # Check if all recipe ingredients are available (or at least 70%)
        match_ratio = len(available & recipe_ingredients) / len(recipe_ingredients)
        if match_ratio >= 0.7:
            matching.append({
                **recipe,
                "match_ratio": match_ratio,
                "missing_ingredients": list(recipe_ingredients - available)
            })
    
    # Sort by match ratio descending
    matching.sort(key=lambda x: x["match_ratio"], reverse=True)
    return matching

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/find-recipes', methods=['POST'])
def api_find_recipes():
    data = request.json
    ingredients = data.get('ingredients', [])
    matching_recipes = find_recipes(ingredients)
    return jsonify({
        "recipes": matching_recipes,
        "total": len(matching_recipes)
    })

@app.route('/api/random-recipe')
def api_random_recipe():
    recipe = random.choice(recipes)
    return jsonify(recipe)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
