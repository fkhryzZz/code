import time
import sys

def print_slow(text, speed):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print() # Pindah ke baris baru setelah satu kalimat selesai

def main():
    # Lirik lagu Impostor Syndrome - Sidney Gish
    lyrics = [
        "Unfortunately, I am",
        "My own dog, my own fur companion",
        "My own old lady on a forum",
        "Who types in glittery decorum",
        "Unfortunately, I take",
        "Myself out walking every day and",
        "I hand my legs to the feet and",
        "I give my head to the leash",
        "",
        "Every other day, I'm wondering",
        "\"What's a human being gotta be like?",
        "What's a way to just be competent?\"",
        "These sweet instincts ruin my life"
    ]
    
    # Loop untuk menampilkan setiap baris lirik
    for line in lyrics:
        print_slow(line, 0.08) # Kecepatan ketikan tiap huruf (0.08 detik)
        time.sleep(0.3)        # Jeda waktu sebelum lirik selanjutnya muncul (0.3 detik)
        
    # Tampilan penutup
    print_slow("\n" + "=" * 50, 0.02)
    print_slow("Impostor Syndrome - Sidney Gish 🎵", 0.06)

if __name__ == "__main__":
    main()