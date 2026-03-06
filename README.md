# 🤖 Chatbot com IA (Python + Streamlit + OpenAI)

Este projeto é um **chatbot simples utilizando Inteligência Artificial**, desenvolvido em **Python** com **Streamlit** para interface e **OpenAI API** para geração de respostas.

O objetivo do projeto é demonstrar a integração entre **frontend, backend e IA utilizando apenas Python**.

---

# 🚀 Tecnologias Utilizadas

- Python
- Streamlit
- OpenAI API
- Session State (controle de histórico da conversa)

---

# 💡 Funcionalidades

✔ Interface de chat interativa  
✔ Envio de perguntas para uma IA  
✔ Recebimento de respostas em tempo real  
✔ Histórico completo da conversa  
✔ Estrutura simples e fácil de entender  

---

# 📂 Estrutura do Projeto
chatbot-streamlit-openai
│
├── src
│   └── main.py
│
├── requirements.txt
└── README.md

---

# ⚙️ Instalação

Clone o repositório:

```bash
git clone https://github.com/JuMartinsDev/chatbot-streamlit-openai.git
````

Entre na pasta do projeto:

```bash
cd chatbot-streamlit-openai
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

---

# ▶️ Executar o Projeto

Para iniciar o chatbot:

```bash
streamlit run src/main.py
```

Após executar o comando, o Streamlit abrirá automaticamente no navegador.

---

# 🧠 Como o Chatbot Funciona

O fluxo do sistema é simples:

1. O usuário digita uma mensagem no chat.
2. A mensagem é exibida na interface.
3. A pergunta é enviada para a API da OpenAI.
4. A IA gera uma resposta.
5. A resposta é exibida no chat.
6. Todas as mensagens ficam salvas no histórico da conversa.

---

# 🗂 Exemplo de Estrutura da Conversa

As mensagens são armazenadas em uma lista com o seguinte formato:

```python
[
    {"role": "user", "content": "Olá"},
    {"role": "assistant", "content": "Olá! Como posso ajudar?"}
]
```

Esse histórico é enviado para a IA para manter o contexto da conversa.

---

# 🔐 Importante

Para utilizar o projeto, é necessário possuir uma API Key da OpenAI.

Você pode obter uma chave em:

[https://platform.openai.com/](https://platform.openai.com/)

Depois disso, substitua no código:

```python
OpenAI(api_key="")
```

---

# 📚 Aprendizados com o Projeto

Este projeto demonstra na prática:

* Integração de APIs externas
* Criação de interface web com Python
* Gerenciamento de estado em aplicações web
* Estruturação de aplicações simples com IA

---

# 📌 Possíveis Melhorias Futuras

* Adicionar streaming da resposta da IA
* Permitir upload de arquivos
* Criar botão para limpar histórico
* Implementar memória de conversa mais avançada

Se você quiser, posso te **criar também o `requirements.txt` pronto** para acompanhar esse README, assim o repositório já fica 100% pronto para subir. Quer que eu faça?
```
