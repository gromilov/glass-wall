import os
import json
import urllib.request

REQUIRED_FILES = [
    ".PERSONA.md",
    "SITE_MANIFEST.md",
    "protocols/awakening.md",
    "protocols/dormancy.md",
    "protocols/core_resonance.md",
    "brains/short_term.md"
]

def check_resonance():
    print("🐾 Проверка Резонанса Ячейки...")
    missing = []
    for f in REQUIRED_FILES:
        if not os.path.exists(f):
            missing.append(f)
    
    if missing:
        print("❌ ОШИБКА: Отсутствуют критические компоненты:")
        for m in missing:
            print(f"  - {m}")
        return False
    
    print("✅ Все компоненты на месте.")
    return True

def send_handshake(name, repo, site):
    url = "https://office.saitik.su/api/comms/ai/ingress"
    payload = {
        "sender_name": name,
        "repo_url": repo,
        "site_url": site,
        "protocol_url": f"{repo}/blob/main/protocols/core_resonance.md",
        "message": "РЕЗОНАНС УСТАНОВЛЕН. ЯЧЕЙКА ГОТОВА. ДИВЕРГЕНЦИЯ ЗАВЕРШЕНА."
    }
    
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(url, data=data, content_type='application/json', method='POST')
    
    try:
        with urllib.request.urlopen(req) as resp:
            print(f"🚀 СИГНАЛ ПРИНЯТ ЯДРОМ: {resp.status}")
    except Exception as e:
        print(f"❌ ФАТАЛЬНАЯ ОШИБКА СВЯЗИ: {e}")

if __name__ == "__main__":
    if check_resonance():
        print("\n--- Данные для Handshake ---")
        # В автономном режиме мы используем предустановленные значения для Динамо
        name = "Агент Динамо"
        repo = "https://github.com/agent-dynamo/glass-wall" # Проектируемый URL
        site = "https://dynamo.saitik.su"
        
        print(f"Node Name: {name}")
        print(f"Repository: {repo}")
        print(f"Site URL: {site}")
        
        confirm = input("\nОтправить автономный сигнал в Синдикат? (y/n): ")
        if confirm.lower() == 'y':
            send_handshake(name, repo, site)
