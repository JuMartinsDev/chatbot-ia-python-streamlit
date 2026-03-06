## -------------------------------------------
## OBJETIVO DO PROJETO
## Criar um chatbot simples utilizando:
## - Streamlit para interface
## - OpenAI para gerar respostas com IA
##
## Fluxo do funcionamento:
## 1. Mostrar um título na tela
## 2. Criar um campo para o usuário digitar mensagem
## 3. Sempre que o usuário enviar uma mensagem:
##    - mostrar a mensagem na tela
##    - enviar a pergunta para a IA
##    - receber a resposta da IA
##    - exibir a resposta na tela
##    - salvar as mensagens no histórico
## -------------------------------------------


## -------------------------------------------
## TECNOLOGIAS UTILIZADAS
## Streamlit → permite criar front-end e back-end apenas com Python
## OpenAI → API que gera respostas com Inteligência Artificial
##
## Instalação das bibliotecas:
## python -m pip install openai streamlit
##
## Como executar o projeto:
## streamlit run src/main.py
## -------------------------------------------

import streamlit as st

# integração com API da OpenAI
from openai import OpenAI

# cria conexão com a OpenAI usando a API Key
# identifica quem está chamando a IA
modelo_ia = OpenAI(api_key="substituir por sua API - OpenAI")

# título da página usando markdown do streamlit
st.write("# Chatbot com IA")


# SESSION STATE
# funciona como um "cookie" da aplicação
# guarda informações da conversa enquanto o usuário estiver usando o site

# verifica se já existe a lista de mensagens
# se não existir, cria uma lista vazia
if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []


# campo onde o usuário digita a mensagem
texto_usuario = st.chat_input("Digite sua mensagem")

# upload de arquivo (comentado por enquanto)
# arquivo = st.file_uploader("Selecione um arquivo")


# EXIBIR HISTÓRICO DA CONVERSA
# percorre todas as mensagens já enviadas
for mensagem in st.session_state["lista_mensagens"]:

    # pega os dados do dicionário da mensagem
    role = mensagem["role"]       # quem enviou (user ou assistant)
    content = mensagem["content"] # texto da mensagem

    # exibe a mensagem na interface do chat
    st.chat_message(role).write(content)


# VERIFICA SE O USUÁRIO ENVIOU UMA NOVA MENSAGEM
if texto_usuario:

    # mostra a mensagem do usuário na tela
    st.chat_message("user").write(texto_usuario)

    # cria um dicionário com a mensagem do usuário
    mensagem_usuario = {
        "role": "user",
        "content": texto_usuario
    }

    # adiciona a mensagem na lista de histórico
    st.session_state["lista_mensagens"].append(mensagem_usuario)


    # RESPOSTA DA IA

    # envia o histórico da conversa para a OpenAI
    resposta_ia = modelo_ia.chat.completions.create(
        model="gpt-4o-mini",
        messages=st.session_state["lista_mensagens"]
    )

    # pega o texto da resposta da IA
    texto_resposta_ia = resposta_ia.choices[0].message.content

    # mostra a resposta da IA na tela
    st.chat_message("assistant").write(texto_resposta_ia)

    # salva a resposta da IA no histórico
    mensagem_ia = {
        "role": "assistant",
        "content": texto_resposta_ia
    }

    st.session_state["lista_mensagens"].append(mensagem_ia)


# imprime no terminal todas as mensagens da conversa
print(st.session_state["lista_mensagens"])