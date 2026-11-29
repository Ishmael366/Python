from flask import Flask,render_template

def create_app(config=None):
 app=Flask(__name__);app.config.update(config or {})
 @app.get('/')
 def index():return render_template('index.html',name='Daniel Nguyen',role='Development · games · visual design',portfolio='https://ishmael366.github.io/DanPortfolio.github.io/',github='https://github.com/Ishmael366')
 return app
if __name__=='__main__':create_app().run(host='127.0.0.1',debug=False)
