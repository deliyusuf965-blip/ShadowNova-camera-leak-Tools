import os
import time
import sys
import json

# Renk Paleti (İstediğin Profesyonel Tonlar)
R = '\033[31m'  # Kırmızı
Y = '\033[33m'  # Sarı
B = '\033[34m'  # Mavi
W = '\033[37m'  # Beyaz
G = '\033[90m'  # Gri
RESET = '\033[0m'

CONFIG_FILE = ".nova_vault.json"

def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

def shadow_nova_banner():
    print(f"{R}")
    print(r"  ███████╗██╗  ██╗ █████╗ ██████╗  ██████╗ ██╗    ██╗")
    print(r"  ██╔════╝██║  ██║██╔══██╗██╔══██╗██╔═══██╗██║    ██║")
    print(r"  ███████╗███████║███████║██║  ██║██║   ██║██║ █╗ ██║")
    print(r"  ╚════██║██╔══██║██╔══██║██║  ██║██║   ██║██║███╗██║")
    print(r"  ███████║██║  ██║██║  ██║██████╔╝╚██████╔╝╚███╔███╔╝")
    print(f"{G}  [{W}VERSIYON: {Y}2.1.0{G}] | [{W}GÜVENLIK: {R}YÜKSEK{G}] | [{W}IMZA: {W}ShadowNova{G}]{RESET}\n")

def professional_box(title, content):
    width = 60
    print(f"{B}╔" + "═" * (width - 2) + "╗")
    print(f"║ {Y}{title.center(width - 4)} {B}║")
    print(f"╠" + "═" * (width - 2) + "╣")
    for line in content:
        print(f"║ {W}{line:<{width - 4}} {B}║")
    print(f"╚" + "═" * (width - 2) + "╝{RESET}")

def get_ngrok_token():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            data = json.load(f)
            return data.get("authtoken")

    clear()
    shadow_nova_banner()
    
    security_note = [
        "Sistemin tünelleme yapabilmesi için Ngrok Key gereklidir.",
        "",
        f"{Y}GÜVENLIK NOTU:{W}",
        "Gireceğiniz Key, sadece cihazınızdaki gizli bir dosyada",
        "saklanır. ShadowNova altyapısı bu bilgiyi hiçbir uzak",
        "sunucuya veya kişiye İLETMEYECEĞİNE garanti verir.",
        "",
        "Anahtarınızı 'ngrok.com' üzerinden ücretsiz alabilirsiniz."
    ]
    
    professional_box("NGROK YETKILENDIRME SISTEMI", security_note)
    
    print(f"\n{G}┌──({R}ShadowNova{G})─[{W}KEY-GİRİŞİ{G}]")
    token = input(f"└─{B}# {W}Ngrok Authtoken: ").strip()
    
    if token:
        with open(CONFIG_FILE, "w") as f:
            json.dump({"authtoken": token}, f)
        print(f"\n{G}[{R}+{G}] {W}Anahtar mühürlendi ve yerel veritabanına kaydedildi.")
        time.sleep(2)
        return token
    else:
        print(f"\n{R}[!] Geçersiz anahtar. İşlem iptal edildi.{RESET}")
        sys.exit()

def run_engine():
    token = get_ngrok_token()
    clear()
    shadow_nova_banner()
    
    # "Tools" Havası Veren Yükleme Sekansı
    process_steps = ["Modül Şifreleme", "Tünel Protokolü", "Site Oluşturma", "Port Yönlendirme"]
    for step in process_steps:
        sys.stdout.write(f"{G}[{W}*{G}] {W}{step} bekleniyor...")
        time.sleep(0.7)
        sys.stdout.write(f"\r{G}[{B}OK{G}] {W}{step} başarıyla tamamlandı.   \n")

    panel_info = [
        f"DURUM: {R}DINLEMEDE (LISTENING)",
        f"KEY: {G}{token[:8]}****************",
        f"LOKASYON: {W}Global (Ngrok)",
        f"YASAL UYARI: {Y}Tüm sorumluluk kullanıcıya aittir.",
        "",
        f"{B}PHISHING LINK: {W}https://secure-nova-cam.ngrok-free.app",
        f"{G}Kurban bu linke girdiğinde kamera aktifleşecektir."
    ]
    
    print("\n")
    professional_box("NOVA-CAMWATCHER KONTROL PANELI", panel_info)
    
    print(f"\n{R}>> {W}Bağlantı bekleniyor... (Terminali Kapatmayın){RESET}")
    # Simüle edilmiş döngü
    try:
        while True:
            time.sleep(10)
    except KeyboardInterrupt:
        print(f"\n{R}[!] ShadowNova Güvenli Çıkış Yapıyor...{RESET}")

if __name__ == "__main__":
    run_engine()

