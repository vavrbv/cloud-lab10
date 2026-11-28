import os

from flask import Flask, render_template

app = Flask(__name__)


# Имзенение маршрута для главной страницы.
@app.route('/')
def hello_world():
    source_app = os.environ.get('SOURCE_APP', 'app')
    return render_template('index.html', source_app=source_app)


if __name__ == '__main__':
    # Для унификации запуска приложения следует вынести параметры запуска в переменные окружения
    # при их изменении не придётся пересобирать образы и обновлять код в репозитории.
    app.run(
        host=os.environ.get('APP_HOST', '0.0.0.0'),
        port=int(os.environ.get('APP_PORT', '8080')),
        debug=os.environ.get('APP_DEBUG', 'false').lower() == 'true',
    )
