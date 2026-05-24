from flask import Flask, render_template, request, redirect, url_for, flash
import database

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

@app.route('/')
def index():
    recipes = database.get_all_recipes()
    return render_template('index.html', recipes=recipes)

@app.route('/recipe/<int:recipe_id>')
def recipe_detail(recipe_id):
    recipe = database.get_recipe(recipe_id)
    if recipe:
        return render_template('recipe_detail.html', recipe=recipe)
    flash('Рецепт не найден', 'error')
    return redirect(url_for('index'))

@app.route('/add', methods=['GET', 'POST'])
def add_recipe():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        ingredients = request.form.get('ingredients', '').strip()
        instructions = request.form.get('instructions', '').strip()

        if not title or not ingredients or not instructions:
            flash('Пожалуйста, заполните все поля', 'error')
            return render_template('add_recipe.html')

        database.add_recipe(title, ingredients, instructions)
        flash('Рецепт успешно добавлен!', 'success')
        return redirect(url_for('index'))

    return render_template('add_recipe.html')

@app.route('/delete/<int:recipe_id>')
def delete_recipe(recipe_id):
    recipe = database.get_recipe(recipe_id)
    if recipe:
        database.delete_recipe(recipe_id)
        flash(f'Рецепт "{recipe["title"]}" удален', 'success')
    else:
        flash('Рецепт не найден', 'error')
    return redirect(url_for('index'))

if __name__ == '__main__':
    database.init_db()
    print("Сервер запущен! Откройте http://127.0.0.1:5000 в браузере")
    app.run(debug=True, host='127.0.0.1', port=5000)