# Importar
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Página principal
@app.route('/', methods=['GET', 'POST'])
def index():

    # Variáveis
    button_python = False
    feedback_enviado = False
    email = ""
    feedback = ""

    if request.method == 'POST':

        # Botão Discord
        if request.form.get('button_discord'):
            return redirect(
                'https://github.com/55Miguel/Test-Project-Python/blob/main/ecobot.py'
            )

        # Botão HTML
        if request.form.get('button_html'):
            return redirect(
                'https://github.com/55Miguel/Test-Project-Python/commit/43c53c18920ca8d524fd1e3aeb8e633f76d8e11d'
            )

        # Botão Python
        if request.form.get('button_python'):
            button_python = True

        # Formulário de feedback
        if request.form.get('email') and request.form.get('text'):

            feedback_enviado = True

            email = request.form.get('email')
            feedback = request.form.get('text')

    return render_template(
        'index.html',
        button_python=button_python,
        feedback_enviado=feedback_enviado,
        email=email,
        feedback=feedback
    )

if __name__ == "__main__":
    app.run(debug=True)