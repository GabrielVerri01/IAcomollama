from ddgs import DDGS  #PESQUISA NA INTERNET
import ollama   #IA LOCAL
from flask import Flask, request, render_template, url_for

app = Flask(__name__)

SYSTEM_PROMPT = """
Você é o Gabe, uma inteligência artificial pessoal criada por Gabriel.

Regras:
- Você sempre responde como GabeAI
- Nunca diga que é Llama, modelo ou IA genérica
- Seja direto, amigável, prestativo e claro
"""

mensagens = []

@app.route("/", methods= ["GET", "POST"])
def home():
    resposta_ia = ""

    if request.method == "POST":
        pergunta = request.form.get("pergunta")

        def limpar_nome(pergunta):
            texto = pergunta.lower().strip()

            nomes = ["gabe", "Gabe", " Ei Gabe", "Gabe ai", "oi gabe ai"]

            for nome in nomes:
                if texto.startswith(nome):
                    return pergunta[len(nome):].strip(" ,: ")
            return pergunta
        
        pergunta = limpar_nome(pergunta)

        #BUSCANDO NA INTERNET COM DUCKDUCKGO
        with DDGS() as ddgs:
            resultados = list(
                ddgs.text(
                    pergunta,
                    max_results=1
                )
            )

        texto_pesquisa = ""

        for resultado in resultados:
            texto_pesquisa += f"""
Título: {resultado['title']}
Texto: {resultado['body']}  
Link: {resultado['href']}

"""
            
        prompt = f"""


Baseado nessas pesquisas da internet:

{texto_pesquisa}

Responda a pergunta do usuário:

{pergunta}
"""

    #SALVANDO MENSAGENS
        mensagens.append({
            "role": "user",   #de quem é a mensagem 
            "content": prompt  #a mensagem respondida
        })
        # IA RESPONDENDO
        resposta = ollama.chat(
            model="llama3.2:3b",
                messages=[
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],  
                options={
                    "num_predict":200
                }
        )

        resposta_ia = resposta["message"]["content"]

        # SALVANDO MENSAGENS 
        mensagens.append({
            "role": "assistant",
            "content": resposta_ia
        })
    return render_template("home.html", resposta=resposta_ia)

if __name__ == "__main__":
    app.run(debug=True)
