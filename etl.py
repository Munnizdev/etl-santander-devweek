import pandas as pd
import requests
import json

# =====================
# EXTRACT
# =====================
df = pd.read_csv('SDW2023.csv')
user_ids = df['UserID'].tolist()
print("IDs carregados:", user_ids)

# Simula os dados que viriam da API do Santander
users = [
    {'id': id, 'name': f'User{id}', 'news': []}
    for id in user_ids
]

print("Usuários extraídos:", [u['name'] for u in users])

# =====================
# TRANSFORM
# =====================
def generate_ai_news(user):
    response = requests.post('http://localhost:11434/api/generate', json={
        "model": "llama3.2",
        "prompt": f"Você é um especialista em marketing bancário. Crie uma mensagem curta para {user['name']} sobre a importância dos investimentos (máximo de 100 caracteres). Responda apenas a mensagem, sem explicações.",
        "stream": False
    })
    return response.json()['response'].strip()

for user in users:
    news = generate_ai_news(user)
    print(f"{user['name']}: {news}")
    user['news'].append({
        "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
        "description": news
    })

# =====================
# LOAD
# =====================
with open('resultado_final.json', 'w', encoding='utf-8') as f:
    json.dump(users, f, ensure_ascii=False, indent=2)

print("\nArquivo resultado_final.json salvo com sucesso!")
print(json.dumps(users, ensure_ascii=False, indent=2))

