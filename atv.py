from flask import Flask , jsonify

app = name Flask(__name__)
@app . route (' / ')
def home () :
    return "<h1>Servidor Online !</h1><p>Bem-vindo ao Backend.</p>"
@app . route (' / saudacao / <nome >')
def saudacao ( nome ):
    return f"Ola , { nome }! Voce acessou uma rota dinamica ."
@app . route (' / produtos ')
def listar_produtos () :
            itens = ['Teclados ', ' Mouse ', ' Monitor ', ' Cadeira Gamer ']
            html = "<h2 > Lista de Produtos </h2 ><ul >"
            for i in itens :
                html += f"<li > {i} </li >"
                html += " </ul >"
                return html
@app . route ('/ somar / <int :v1 >/ < int :v2 >')
 def somar ( v1 , v2 ):
                    res = v1 + v2
    return f"O resultado da soma e: { res }"
@app . route ('/api / status ')
def status_api () :
    dado= {
         " servidor ": " HSC Core ",
         " status ": "Operacional ",
         " temperatura_cpu ": 45.8 ,
         " usuarios_online ": 12
                      }
                      return jsonify ( dados )
                      if __name__ == ' __main__ ':
                        app . run ( debug = True )