from flask import Flask, request, redirect

app = Flask(__name__)

# Простая база данных в памяти (временное хранилище)
recipes_db = []
next_id = 1

@app.route('/')
def index():
    # Создаем HTML прямо в коде
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Кулинарная книга</title>
        <meta charset="UTF-8">
        <style>
            body { font-family: Arial; margin: 40px; background: #f0f0f0; }
            .container { max-width: 800px; margin: auto; background: white; padding: 20px; border-radius: 10px; }
            h1 { color: #333; }
            .recipe { border: 1px solid #ddd; margin: 10px 0; padding: 10px; }
            button { background: #4CAF50; color: white; padding: 8px 16px; border: none; cursor: pointer; }
            .delete { background: #f44336; }
            input, textarea { width: 100%; padding: 8px; margin: 5px 0 15px 0; border: 1px solid #ddd; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🍳 Кулинарная книга</h1>
            <a href="/add">➕ Добавить рецепт</a>
            <hr>
            <h2>Все рецепты</h2>
    '''
    
    if recipes_db:
        for recipe in recipes_db:
            html += f'''
            <div class="recipe">
                <strong>{recipe['title']}</strong>
                <a href="/delete/{recipe['id']}" style="color:red; float:right;">Удалить</a>
                <br>
                <a href="/recipe/{recipe['id']}">Посмотреть рецепт</a>
            </div>
            '''
    else:
        html += '<p>Нет рецептов. Добавьте первый!</p>'
    
    html += '''
        </div>
    </body>
    </html>
    '''
    return html

@app.route('/add', methods=['GET', 'POST'])
def add_recipe():
    if request.method == 'POST':
        global next_id
        title = request.form.get('title', '').strip()
        ingredients = request.form.get('ingredients', '').strip()
        instructions = request.form.get('instructions', '').strip()
        
        if title and ingredients and instructions:
            recipes_db.append({
                'id': next_id,
                'title': title,
                'ingredients': ingredients,
                'instructions': instructions
            })
            next_id += 1
            return redirect('/')
    
    # Форма для добавления
    form_html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Добавить рецепт</title>
        <meta charset="UTF-8">
        <style>
            body { font-family: Arial; margin: 40px; background: #f0f0f0; }
            .container { max-width: 800px; margin: auto; background: white; padding: 20px; border-radius: 10px; }
            input, textarea { width: 100%; padding: 8px; margin: 5px 0 15px 0; border: 1px solid #ddd; }
            button { background: #4CAF50; color: white; padding: 8px 16px; border: none; cursor: pointer; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>➕ Добавить рецепт</h1>
            <form method="POST">
                <div>
                    <label><strong>Название блюда:</strong></label><br>
                    <input type="text" name="title" required>
                </div>
                <div>
                    <label><strong>Ингредиенты:</strong></label><br>
                    <textarea name="ingredients" rows="5" required></textarea>
                </div>
                <div>
                    <label><strong>Приготовление:</strong></label><br>
                    <textarea name="instructions" rows="8" required></textarea>
                </div>
                <button type="submit">Сохранить рецепт</button>
                <a href="/">Отмена</a>
            </form>
        </div>
    </body>
    </html>
    '''
    return form_html

@app.route('/recipe/<int:recipe_id>')
def recipe_detail(recipe_id):
    recipe = None
    for r in recipes_db:
        if r['id'] == recipe_id:
            recipe = r
            break
    
    if recipe:
        detail_html = f'''
        <!DOCTYPE html>
        <html>
        <head>
            <title>{recipe['title']}</title>
            <meta charset="UTF-8">
            <style>
                body {{ font-family: Arial; margin: 40px; background: #f0f0f0; }}
                .container {{ max-width: 800px; margin: auto; background: white; padding: 20px; border-radius: 10px; }}
                pre {{ background: #f9f9f9; padding: 10px; white-space: pre-wrap; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>{recipe['title']}</h1>
                <h3>📝 Ингредиенты:</h3>
                <pre>{recipe['ingredients']}</pre>
                <h3>👨‍🍳 Приготовление:</h3>
                <pre>{recipe['instructions']}</pre>
                <p>
                    <a href="/">← Назад к рецептам</a>
                    <a href="/delete/{recipe_id}" style="color:red; margin-left:20px;">Удалить рецепт</a>
                </p>
            </div>
        </body>
        </html>
        '''
        return detail_html
    
    return "Рецепт не найден", 404

@app.route('/delete/<int:recipe_id>')
def delete_recipe(recipe_id):
    global recipes_db
    recipes_db = [r for r in recipes_db if r['id'] != recipe_id]
    return redirect('/')

if __name__ == '__main__':
    print("=" * 50)
    print("СЕРВЕР ЗАПУЩЕН!")
    print("Откройте в браузере: http://127.0.0.1:5000")
    print("=" * 50)
    app.run(debug=True, host='127.0.0.1', port=5000)