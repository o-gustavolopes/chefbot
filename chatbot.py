import random
import nltk
from flask import Flask, render_template, request, jsonify
from nltk.chat.util import Chat, reflections

app = Flask(__name__)

pares = [
    [
        r"Oi|Olá|Opa|E aí",
        ["Olá! Posso te ajudar com receitas!"]
    ],

    [
        r".*bolo.*",
        ["Receita de bolo:\n- farinha\n- ovos\n- açúcar\nModo de preparo: misture tudo e asse."]
    ],

    [
        r".*pizza.*",
        ["Receita de pizza:\n- massa\n- molho\n- queijo\nAsse por 20 minutos."]
    ],

    [
        r".*macarr[aã]o.*",
        ["Receita de macarrão:\nCozinhe o macarrão e adicione molho de tomate."]
    ],

    [
        r"(.*)\?",
        ["Não tenho uma resposta específica, mas posso te sugerir uma receita!"]
    ],

    [
        r"(.*)",
        ["Não entendi... Tente pedir uma receita, tipo 'bolo' ou 'pizza'."]
    ],
]

pares.extend([
    [r"(.*)", ["Entendi. Diga-me mais.", "Pode me contar mais sobre isso?", "Interessante. Conte-me mais..."]],
])

reflexoes = {
    "eu": "você",
    "meu": "seu",
    "você": "eu",
    "seu": "meu",
    "eu sou": "você é",
    "você é": "eu sou",
    "você estava": "eu estava",
    "eu estava": "você estava",
}

chatbot = Chat(pares, reflections)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    mensagem = request.json['mensagem']
    resposta = chatbot.respond(mensagem)
    return jsonify({'resposta': resposta})

app.run(debug=True)