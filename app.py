from ddgs import DDGS  #PESQUISA NA INTERNET
import ollama   #IA LOCAL

mensagens = []

#LOOPING PARA CONVERSA CONTINUA 
while True: 

    pergunta = input("\nVocê:") 

    #comando para sair do loop
    if pergunta.lower() in ["sair", "exit", "quit"]:
        print("Até mais!")
        break

    print("\nVerificando para você...\n")

    #BUSCANDO NA INTERNET COM DUCKDUCKGO
    with DDGS() as ddgs:

        resultados = list(
            ddgs.text(
                pergunta,
                max_results=3
            )
        )

    texto_pesquisa = ""

    for resultado in resultados:
        texto_pesquisa += f"""
Título: {resultado['title']}
Texto: {resultado['body']}
Link: {resultado['href']}

"""

    # =========================
    # PROMPT FINAL
    # =========================

    prompt = f"""
Baseado nessas pesquisas da internet:

{texto_pesquisa}

Responda a pergunta do usuário:

{pergunta}
"""

    #SALVANDO MENSAGENS
    mensagens.append(
        {
            "role": "user",   #de quem é a mensagem 
            "content": prompt  #a mensagem respondida
        }
    )
    # IA RESPONDENDO
    resposta = ollama.chat(
        model="mistral",
        messages=mensagens
    )

    resposta_ia = resposta["message"]["content"]

    print("\nIA:\n")
    print(resposta_ia)

    # SALVANDO MENSAGENS 
    mensagens.append(
        {
            "role": "assistant",
            "content": resposta_ia
        }
    )
    

