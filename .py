import os
import sys
import time
from typing import List

# -------------------- ANSI Color Codes --------------------
class Colors:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'

    # Colors
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'

    # Bright colors
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'

    # Background colors
    BG_BLUE = '\033[44m'
    BG_CYAN = '\033[46m'
    BG_MAGENTA = '\033[45m'

# -------------------- Game Class --------------------
class BayanganKoridor:
    def __init__(self):
        self.current_scene = 'prolog'
        self.width = 80
        # Game state trackers for branching outcomes
        self.state = {
            'screenshot_sent': False,
            'wore_has_friend': False,   # apakah Ardi punya teman yg bisa membela (Nadia)
            'friend_helped': False,
            'recorded': False,
            'called_teacher': False,
            'physical_injury': False,
            'police_involved': False,
            'witness_present': False,
            'avoided_everything': False,
            'asked_to_fetch_laptop': False,
            'told_wali': False,
            'hp_off': False,
            'went_to_perpus': False
        }

    # ---------------- UI Helpers ----------------
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def typewriter_effect(self, text: str, speed: float = 0.01):
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(speed)
        print()

    def print_gradient_line(self, char: str = '═'):
        colors = [Colors.BLUE, Colors.CYAN, Colors.BRIGHT_CYAN, Colors.CYAN, Colors.BLUE]
        line = ''
        segment_length = self.width // len(colors)
        for i, color in enumerate(colors):
            line += color + (char * segment_length)
        print(line + Colors.RESET)

    def print_header(self, text: str):
        self.print_gradient_line('═')
        padding = (self.width - len(text) - 4) // 2
        left = ' ' * max(0, padding)
        right = ' ' * max(0, padding)
        print(f"{Colors.BRIGHT_CYAN}║{left}{Colors.BOLD}{Colors.BRIGHT_YELLOW}{text}{Colors.RESET}{Colors.BRIGHT_CYAN}{right}║{Colors.RESET}")
        self.print_gradient_line('═')
        print()

    def print_box(self, text: str, color: str = Colors.CYAN):
        lines = text.split('\n')
        max_len = max(len(line) for line in lines)
        print(f"{color}╔{'═' * (max_len + 2)}╗{Colors.RESET}")
        for line in lines:
            padding = max_len - len(line)
            print(f"{color}║{Colors.RESET} {Colors.BRIGHT_WHITE}{line}{' ' * padding} {color}║{Colors.RESET}")
        print(f"{color}╚{'═' * (max_len + 2)}╝{Colors.RESET}")
        print()

    def print_section(self, title: str, content: str):
        print(f"\n{Colors.BRIGHT_YELLOW}{Colors.BOLD}╭─ {title}{Colors.RESET}")
        for line in content.split('\n'):
            if line.strip():
                print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {Colors.WHITE}{line}{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}╰{'─' * 50}{Colors.RESET}\n")

    def get_choice(self, options: List[str]) -> str:
        print(f"\n{Colors.BRIGHT_MAGENTA}{Colors.BOLD}╔═══ PILIHAN ANDA ═══╗{Colors.RESET}")
        for i, option in enumerate(options, 1):
            print(f"{Colors.BRIGHT_MAGENTA}║{Colors.RESET} {Colors.BRIGHT_YELLOW}[{i}]{Colors.RESET} {Colors.BRIGHT_WHITE}{option}{Colors.RESET}")
        print(f"{Colors.BRIGHT_MAGENTA}╚{'═' * 20}╝{Colors.RESET}\n")

        while True:
            choice = input(f"{Colors.BRIGHT_CYAN}➤ Masukkan pilihan (1-{len(options)}): {Colors.RESET}")
            if choice.isdigit() and 1 <= int(choice) <= len(options):
                return str(choice)
            print(f"{Colors.BRIGHT_RED}✗ Pilihan tidak valid! Coba lagi.{Colors.RESET}")

    def press_enter(self):
        input(f"\n{Colors.BRIGHT_GREEN}[Tekan ENTER untuk melanjutkan]{Colors.RESET}")

    # -------------------- Scenes --------------------

    def prolog(self):
        self.clear_screen()
        self.print_header("🎮 BAYANGAN DI KORIDOR — PROLOG")
        prolog_text = (
            "Suara bel masuk pagi itu terdengar nyaring, tapi Ardi justru merasa jantungnya semakin mengecil.\n"
            "Sudah tiga bulan ini, ia menjadi sasaran Dimas dan kelompoknya. Tidak ada satu pun alasan jelas kenapa itu dimulai—\n"
            "seperti banyak kasus bullying lainnya: tanpa sebab, tanpa logika.\n\n"
            "Ardi menarik napas panjang.\n"
            "“Semoga hari ini aman,” gumamnya.\n\n"
            "Namun harapan itu cepat hancur."
        )
        self.typewriter_effect(prolog_text, 0.01)
        self.press_enter()
        self.current_scene = 'scene_1'

    def scene_1(self):
        # GERBANG SEKOLAH
        self.clear_screen()
        self.print_header("SCENE 1 — GERBANG SEKOLAH")
        scene_text = (
            "Saat memasuki gerbang, Ardi melihat Dimas berdiri bersama dua rekannya, Raga dan Ferry.\n"
            "Mereka memandangi Ardi seperti pemangsa yang baru menemukan mangsa segar.\n\n"
            "Dimas menepuk-nepuk bahu Ardi dan berkata:\n"
            "“Eh, Ardiii… sini dulu deh. Lama kita nggak ngobrol.”\n\n"
            "Ardi menelan ludah. Tangan gemetar."
        )
        self.typewriter_effect(scene_text, 0.01)

        choice = self.get_choice([
            "Berhenti dan mendengarkan",
            "Berusaha menghindar",
            "Mengacuhkan dan berjalan cepat ke kelas"
        ])

        if choice == '1':
            # Berhenti dan mendengarkan
            self.typewriter_effect("Dimas tersenyum puas.\n“Besok gue butuh lo bawain laptop gue dari rumah. Rumah gue deket rumah lo kan? Sekalian aja.”\n", 0.01)
            # mark asked laptop
            self.state['asked_to_fetch_laptop'] = True
            self.press_enter()
            self.current_scene = 'scene_2_version_plain'
        elif choice == '2':
            # Berusaha menghindar
            self.typewriter_effect('Ardi berkata terbata: "Aku… telat. Ada tugas."\nFerry langsung menghalangi. "Tugas apaan? Kita bantu deh."\nDimas menarik tas Ardi.\n', 0.01)
            self.press_enter()
            self.current_scene = 'scene_2_version_kasar'
        else:
            # Mengacuhkan
            self.typewriter_effect('Ardi berjalan cepat. Dimas menatap tajam.\n"Wah, sekarang berani ya?"\nArdi merasakan bahaya yang akan memburunya sepanjang hari.\n', 0.01)
            self.state['avoided_everything'] = True
            self.press_enter()
            self.current_scene = 'scene_2_version_diam'

    def scene_2_version_plain(self):
        # DI DALAM KELAS — versi ketika Ardi berhenti mendengarkan
        self.clear_screen()
        self.print_header("SCENE 2 — DI DALAM KELAS (Tugas 'kecil')")
        scene = (
            "Suasana kelas 8C ramai. Ardi duduk di pojok dengan gelisah.\n"
            "Ketika pelajaran matematika hampir mulai, notifikasi WhatsApp berbunyi. Grup kelas heboh.\n\n"
            "Seseorang mengunggah foto Ardi di depan gerbang tadi, dengan caption:\n"
            "“BODY SHAMING ALERT 😂😂😂”\n"
            "Emoji tawa mengalir seperti banjir kecil yang menelan harga diri Ardi.\n"
        )
        self.typewriter_effect(scene, 0.01)
        choice = self.get_choice([
            "Membalas dan menegur",
            "Diam dan mematikan HP",
            "Screenshot dan kirim ke wali kelas"
        ])

        if choice == '1':
            # Membalas dan menegur
            self.typewriter_effect('Balasan itu justru membuat mereka makin ganas.\nDimas menulis: "Lo nyolot? Abis sekolah, belakang lapangan, ya."\n', 0.01)
            self.press_enter()
            # escalate
            self.current_scene = 'scene_3_tantangan'
        elif choice == '2':
            # Diam dan mematikan HP
            self.typewriter_effect('Ardi tidak kuat membacanya. Ia memejamkan mata, berharap badai mereda. Tapi tidak.\nSore nanti, akan ada sesuatu yang menunggu.\n', 0.01)
            self.state['hp_off'] = True
            self.press_enter()
            self.current_scene = 'scene_3_diam_berbahaya'
        else:
            # Screenshot dan kirim ke wali kelas
            self.typewriter_effect('Wali kelas berjanji akan memanggil mereka.\nNamun, salah satu murid melihat Ardi menghadap guru. Kabar itu menyebar cepat.\n"Ngaduan!" "Mental prajurit!"\n', 0.01)
            self.state['screenshot_sent'] = True
            self.state['called_teacher'] = True
            self.press_enter()
            self.current_scene = 'scene_3_kebocoran'

    def scene_2_version_kasar(self):
        # Versi kasar langsung di gerbang -> masuk kelas with tension
        self.clear_screen()
        self.print_header("SCENE 2 — DI DALAM KELAS (Versi Kasar)")
        scene = (
            "Ardi masuk ke kelas dengan tas yang tertarik. Beberapa menatap dan tertawa.\n"
            "Foto dan caption mengejek sudah tersebar.\n"
        )
        self.typewriter_effect(scene, 0.01)
        choice = self.get_choice([
            "Membalas dan menegur (resiko konfrontasi)",
            "Diam dan mematikan HP",
            "Langsung lapor wali kelas (berisiko dikucilkan)"
        ])
        if choice == '1':
            self.typewriter_effect('Membalas memicu Dimas. Mereka menantang Ardi untuk bertemu sore.\n', 0.01)
            self.press_enter()
            self.current_scene = 'scene_3_tantangan'
        elif choice == '2':
            self.typewriter_effect('Ardi mematikan HP, mencoba menjauh dari hiruk.\nSore nanti keadaan tetap tegang.\n', 0.01)
            self.state['hp_off'] = True
            self.press_enter()
            self.current_scene = 'scene_3_diam_berbahaya'
        else:
            self.typewriter_effect('Ardi melapor ke wali kelas. Kabar menyebar: "Ngaduan!"\nDimas semakin marah karena merasa ','ditinggalkan', 'oleh kawan-kawannya.\n', 0.01)
            self.state['called_teacher'] = True
            self.press_enter()
            self.current_scene = 'scene_3_kebocoran'

    def scene_2_version_diam(self):
        # Ancaman Diam branch
        self.clear_screen()
        self.print_header("SCENE 2 — DI DALAM KELAS (Ancaman Diam)")
        scene = (
            "Ardi mencoba tenang namun rasa takut menetap. Grup WA penuh ejekan.\n"
            "Ardi memilih untuk diam. Tak lama, kabar pertemuan sore beredar di antara mereka.\n"
        )
        self.typewriter_effect(scene, 0.01)
        choice = self.get_choice([
            "Diam terus dan menghindar sore ini",
            "Mencoba menghubungi wali atau keluarga",
            "Usahakan mencari saksi/teman yang peduli"
        ])
        if choice == '1':
            self.typewriter_effect('Ardi memilih menghindar, berharap itu akan reda.\n', 0.01)
            self.state['avoided_everything'] = True
            self.press_enter()
            self.current_scene = 'scene_3_diam_berbahaya'
        elif choice == '2':
            self.typewriter_effect('Ardi menghubungi orang tua. Orang tua khawatir dan menganjurkan datang ke sekolah besok.\n', 0.01)
            self.state['told_wali'] = True
            self.press_enter()
            self.current_scene = 'scene_3_kebocoran'
        else:
            self.typewriter_effect('Ardi mencari teman. Jika dia punya teman seperti Nadia, peluang berubah.\n', 0.01)
            # allow chance to have friend; ask player whether Ardi memiliki sahabat
            resp = input(f"{Colors.BRIGHT_CYAN}Apakah Ardi punya teman dekat (mis. Nadia) yang bisa membela? (y/n): {Colors.RESET}").strip().lower()
            if resp.startswith('y'):
                self.state['wore_has_friend'] = True
                self.typewriter_effect('Nadia ada di kelas hari itu.\n', 0.01)
            else:
                self.state['wore_has_friend'] = False
                self.typewriter_effect('Tidak ada teman yang tampak mau membantu.\n', 0.01)
            self.press_enter()
            self.current_scene = 'scene_3_kebocoran' if self.state['told_wali'] or self.state['called_teacher'] else 'scene_3_diam_berbahaya'

    def scene_3_tantangan(self):
        # SCENE 3 — Tantangan (dimulai ketika mereka menantang)
        self.clear_screen()
        self.print_header("SCENE 3 — TANTANGAN")
        scene = (
            "Sore hari, suasana di sekolah terasa berat.\n"
            "Ferry mendatangi Ardi dan menyampaikan pesan Dimas: 'Dimas mau ketemu di belakang ruang OSIS. Katanya penting.'\n"
            "Ardi merasakan sesuatu tidak beres."
        )
        self.typewriter_effect(scene, 0.01)

        choice = self.get_choice([
            "Datang ke tempat itu (hadapi)", 
            "Menolak dan tetap di kantin",
            "Mengajak teman (jika punya hubungan baik)",
            "Pergi ke perpustakaan (menghindar)"
        ])

        if choice == '1':
            self.typewriter_effect('Ardi datang ke belakang OSIS. Dimas sudah menunggu dan langsung bersikap agresif.\n', 0.01)
            self.press_enter()
            self.current_scene = 'scene_4_konfrontasi'
        elif choice == '2':
            self.typewriter_effect('Ardi menolak. Ferry melapor ke Dimas. Mereka marah karena ditolak.\n', 0.01)
            self.press_enter()
            self.current_scene = 'scene_4_konfrontasi_harder'
        elif choice == '3':
            if self.state.get('wore_has_friend'):
                self.typewriter_effect('Nadia datang bersamamu. Ia menatap Dimas dengan berani.\n', 0.01)
                self.state['friend_helped'] = True
                self.state['witness_present'] = True
                self.press_enter()
                self.current_scene = 'scene_4_konfrontasi_with_witness'
            else:
                self.typewriter_effect('Kamu tidak punya teman yang mendukung. Sendiri tetap terasa berat.\n', 0.01)
                self.state['witness_present'] = False
                self.press_enter()
                self.current_scene = 'scene_4_konfrontasi'
        else:
            self.typewriter_effect('Ardi pergi ke perpustakaan. Ada sedikit kedamaian, tetapi Dimas mencari dan semakin marah.\n', 0.01)
            self.state['went_to_perpus'] = True
            self.press_enter()
            self.current_scene = 'scene_4_pengejaran'

    def scene_3_diam_berbahaya(self):
        # SCENE 3 — Diam yang Berbahaya
        self.clear_screen()
        self.print_header("SCENE 3 — DIAM YANG BERBAHAYA")
        scene = (
            "Diam yang dipilih Ardi tidak membuat masalah hilang. Malah menumpuk.\n"
            "Dimas merasa punya 'kekuatan' karena tidak ada konsekuensi.\n"
            "Malam hari, pesan ancaman muncul lagi — mereka meminta bertemu."
        )
        self.typewriter_effect(scene, 0.01)
        self.press_enter()
        self.current_scene = 'scene_3_tantangan'  # masuk ke tantangan untuk opsi konfrontasi selanjutnya

    def scene_3_kebocoran(self):
        # SCENE 3 — Kebocoran Rahasia (lapor wali/teacher)
        self.clear_screen()
        self.print_header("SCENE 3 — KEBOCORAN (Melapor)")
        scene = (
            "Wali kelas tahu dan mencoba membantu. Namun di lingkungan sekolah, kabar 'ngadu' menjadi cap bagi Ardi.\n"
            "Beberapa murid mengejek 'ngaduan' dan menantang Ardi makin keras.\n"
            "Dimas merasa dipermalukan dan ingin menegaskan dominasinya."
        )
        self.typewriter_effect(scene, 0.01)
        self.press_enter()
        # Lanjut ke scene 4, tapi dengan intensitas berbeda
        self.current_scene = 'scene_4_konfrontasi'

    def scene_4_konfrontasi(self):
        # SCENE 4 — Konfrontasi (biasa)
        self.clear_screen()
        self.print_header("SCENE 4 — KONFRONTASI")
        scene = (
            "Di belakang ruang OSIS, Dimas menuntut Ardi 'mengaku salah' padahal Ardi tidak melakukan apa-apa.\n"
            "Dimas: 'Kalo lo nggak mau masalah panjang… minta maaf.'\n"
            "Ardi gelisah."
        )
        self.typewriter_effect(scene, 0.01)

        choice = self.get_choice([
            "Minta maaf",
            "Melawan dan menolak",
            "Berteriak minta bantuan",
            "Mengeluarkan HP dan merekam"
        ])

        if choice == '1':
            self.typewriter_effect('Ardi memilih minta maaf karena takut. Dimas puas dan pergi—tapi ini bukan akhir.\n', 0.01)
            self.state['avoided_everything'] = True
            self.press_enter()
            self.current_scene = 'ending_1'
        elif choice == '2':
            # melawan -> guru melihat -> sanksi
            self.typewriter_effect('Ardi menolak. Konflik memanas. Dimas memukul meja dan suasana menjadi kacau.\n', 0.01)
            # chance that guru sees
            seen = True
            if seen:
                self.typewriter_effect('Seorang guru lewat dan melihat. Kasus pecah dan guru membawa mereka ke ruang BK.\n', 0.01)
                self.state['witness_present'] = True
                self.press_enter()
                self.current_scene = 'ending_2'
            else:
                # if not seen, escalate to worse
                self.typewriter_effect('Tidak ada guru yang melihat. Pertengkaran berlanjut menjadi fisik.\n', 0.01)
                self.state['physical_injury'] = True
                self.press_enter()
                self.current_scene = 'ending_4'
        elif choice == '3':
            self.typewriter_effect('Ardi berteriak minta bantuan. Guru penjaga kantin mendengar dan datang.\n', 0.01)
            self.state['called_teacher'] = True
            self.press_enter()
            self.current_scene = 'ending_3'
        else:
            # merekam -> video bukti -> perebutan -> cedera
            self.typewriter_effect('Ardi mengeluarkan HP dan mulai merekam. Dimas panik dan mencoba merebut HP.\n', 0.01)
            self.state['recorded'] = True
            # perebutan
            self.typewriter_effect('Dalam perebutan itu, Ardi terjatuh. Kepalanya terbentur lantai. Gelap.\n', 0.01)
            self.state['physical_injury'] = True
            # because there's a video, police might get involved
            self.state['police_involved'] = True
            self.press_enter()
            self.current_scene = 'ending_4'

    def scene_4_konfrontasi_harder(self):
        # SCENE 4 — Konfrontasi lebih keras (ketika menolak)
        self.clear_screen()
        self.print_header("SCENE 4 — KONFRONTASI (VERSI LEBIH KERAS)")
        scene = (
            "Menolak mengundang reaksi lebih keras. Mereka memenuhi tekanan ke Ardi.\n"
            "Ada ancaman fisik dan tekanan psikologis."
        )
        self.typewriter_effect(scene, 0.01)
        # choices similar but with higher chance of physical
        choice = self.get_choice([
            "Minta maaf (untuk menenangkan)",
            "Melawan (resiko besar)",
            "Berlari dan mencari guru",
            "Mencoba nego dengan tenang"
        ])
        if choice == '1':
            self.typewriter_effect('Ardi minta maaf lagi untuk menghindari cedera. Bullying tetap berulang.\n', 0.01)
            self.state['avoided_everything'] = True
            self.press_enter()
            self.current_scene = 'ending_1'
        elif choice == '2':
            self.typewriter_effect('Melawan berujung pada bentrokan. Beberapa orang melihat dan merekam.\n', 0.01)
            self.state['physical_injury'] = True
            self.state['witness_present'] = True
            self.press_enter()
            self.current_scene = 'ending_2'
        elif choice == '3':
            self.typewriter_effect('Ardi berlari, mencari guru. Guru mendengar dan menghentikan perkelahian.\n', 0.01)
            self.state['called_teacher'] = True
            self.press_enter()
            self.current_scene = 'ending_3'
        else:
            self.typewriter_effect('Ardi mencoba nego, tapi Dimas tidak terima. Konflik berlanjut.\n', 0.01)
            self.state['physical_injury'] = True
            self.press_enter()
            self.current_scene = 'ending_4'

    def scene_4_konfrontasi_with_witness(self):
        # SCENE 4 — Konfrontasi dengan saksi/teman (Nadia)
        self.clear_screen()
        self.print_header("SCENE 4 — KONFRONTASI (DENGAN SAKSI)")
        scene = (
            "Nadia berdiri di belakang Ardi.\n"
            "Nadia: 'Kalian keterlaluan.'\n"
            "Raga menertawakan. Ketegangan meningkat. Namun kehadiran Nadia membuat beda.\n"
        )
        self.typewriter_effect(scene, 0.01)
        # choices
        choice = self.get_choice([
            "Nadia bicara pada guru (mencari otoritas)",
            "Nadia melindungi Ardi dengan fisik",
            "Kedua: Nadia panggil guru, Ardi rekam"
        ])
        if choice == '1':
            self.typewriter_effect('Nadia melapor ke guru. Guru datang dan menghentikan mereka. Kasus segera ditindaklanjuti.\n', 0.01)
            self.state['witness_present'] = True
            self.press_enter()
            self.current_scene = 'ending_5'
        elif choice == '2':
            self.typewriter_effect('Nadia berdiri di depan Ardi; ketegangan memuncak. Ada dorong-mendorong.\n', 0.01)
            # may escalate to teacher involvement
            self.state['physical_injury'] = False
            self.state['witness_present'] = True
            self.press_enter()
            self.current_scene = 'ending_5'
        else:
            self.typewriter_effect('Nadia panggil guru dan Ardi merekam. Dengan saksi dan bukti rekaman, tindakan diambil.\n', 0.01)
            self.state['recorded'] = True
            self.state['witness_present'] = True
            self.press_enter()
            self.current_scene = 'ending_5'

    def scene_4_pengejaran(self):
        # Pengejaran ke perpustakaan
        self.clear_screen()
        self.print_header("SCENE 4 — PENGECEK (PERPUSTAKAAN)")
        scene = (
            "Ardi bersembunyi di perpustakaan. Awalnya aman, tapi Dimas mencari dan menemukannya.\n"
            "Konfrontasi terjadi di koridor dekat perpustakaan."
        )
        self.typewriter_effect(scene, 0.01)
        # options
        choice = self.get_choice([
            "Coba sembunyi lagi dan minta bantuan guru",
            "Menghadapi agar cepat selesai",
            "Rekam diam-diam dan lapor ke wali"
        ])
        if choice == '1':
            self.typewriter_effect('Ardi bersembunyi, guru dipanggil, guru menolong. Namun efek trauma tetap ada.\n', 0.01)
            self.state['called_teacher'] = True
            self.press_enter()
            self.current_scene = 'ending_3'
        elif choice == '2':
            self.typewriter_effect('Konfrontasi fisik tak terhindarkan. Ardi cedera.\n', 0.01)
            self.state['physical_injury'] = True
            self.state['police_involved'] = False
            self.press_enter()
            self.current_scene = 'ending_4'
        else:
            self.typewriter_effect('Ardi merekam secara diam-diam. Video menjadi bukti. Tindakan diambil.\n', 0.01)
            self.state['recorded'] = True
            self.state['police_involved'] = True
            self.press_enter()
            self.current_scene = 'ending_4'

    # -------------------- Endings --------------------

    def ending_1(self):
        # Lingkaran Tanpa Ujung — minta maaf tapi bullying berlanjut
        self.clear_screen()
        self.print_header("ENDING 1 — LINGKARAN TANPA UJUNG")
        content = (
            "Ardi memilih minta maaf demi keselamatan sesaat. Dimas puas.\n"
            "Namun itu bukan solusi: bullying berlanjut setiap minggu, rutin dan sistemik.\n"
            "Ardi selamat secara fisik, tapi luka psikologis membekas.\n\n"
            "KESIMPULAN: Perlindungan instan tanpa penyelesaian struktural gagal menghentikan siklus."
        )
        self.print_section("Refleksi", content)
        self.press_enter()
        self.current_scene = 'post_ending_options'

    def ending_2(self):
        # Kebenaran Terungkap — guru/sanksi
        self.clear_screen()
        self.print_header("ENDING 2 — KEBENARAN TERUNGKAP")
        content = (
            "Konflik memuncak dan pihak sekolah melihat/terlibat. Kasus dibawa ke BK dan ada investigasi.\n"
            "Dimas mendapatkan sanksi disiplin yang cukup berat. Ardi mendapat perlindungan (TPPK/intervensi).\n\n"
            "KESIMPULAN: Berani melawan (atau bukti dan saksi) membawa perubahan; proses hukum internal sekolah bekerja."
        )
        self.print_section("Refleksi", content)
        self.press_enter()
        self.current_scene = 'post_ending_options'

    def ending_3(self):
        # Tertolong — guru datang
        self.clear_screen()
        self.print_header("ENDING 3 — TERTOLONG")
        content = (
            "Berteriak dan memanggil guru menyelamatkan Ardi pada saat itu.\n"
            "Bullying mereda karena intervensi langsung, tetapi trauma dan rasa takut masih butuh penanganan.\n\n"
            "KESIMPULAN: Otoritas yang cepat dan lingkungan responsif menyelamatkan nyawa, tetapi pemulihan masih diperlukan."
        )
        self.print_section("Refleksi", content)
        self.press_enter()
        self.current_scene = 'post_ending_options'

    def ending_4(self):
        # Krisis — cedera, polisi terlibat
        self.clear_screen()
        self.print_header("ENDING 4 — KRISIS")
        content = (
            "Ardi terluka parah (cedera kepala). Ia dirawat di rumah sakit. Video atau bukti kuat membuat kasus ini naik ke ranah kepolisian dan KPAI.\n"
            "Sanksi berat dan proses hukum mungkin terjadi, tetapi korban mengalami trauma mendalam.\n\n"
            "KESIMPULAN: Kekerasan fisik menghasilkan konsekuensi hukum, tetapi korban menanggung beban trauma."
        )
        self.print_section("Refleksi", content)
        self.press_enter()
        self.current_scene = 'post_ending_options'

    def ending_5(self):
        # Solidaritas — saksi membela
        self.clear_screen()
        self.print_header("ENDING 5 — SOLIDARITAS")
        content = (
            "Karena ada teman yang berani (seperti Nadia), Ardi mendapat dukungan langsung.\n"
            "Guru datang dan ada tindakan cepat—bahkan teman sekelas lain mulai mempertanyakan perilaku Dimas.\n\n"
            "KESIMPULAN: Solidaritas teman dan saksi dapat memecah kekuatan pelaku; keberanian kolektif penting."
        )
        self.print_section("Refleksi", content)
        self.press_enter()
        self.current_scene = 'post_ending_options'

    def ending_6(self):
        # Membuka Luka — melarikan diri panjang, akhirnya buka diri
        self.clear_screen()
        self.print_header("ENDING 6 — MEMBUKA LUKA")
        content = (
            "Ardi terus menghindar, tidak melapor, sampai suatu hari ia tidak masuk sekolah seminggu.\n"
            "Wali kelas datang ke rumahnya. Perlahan Ardi membuka diri dan mendapat pertolongan—butuh waktu lama.\n\n"
            "KESIMPULAN: Menghindar membawa konsekuensi; penyelamatan seringkali datang terlambat tapi masih memungkinkan pemulihan."
        )
        self.print_section("Refleksi", content)
        self.press_enter()
        self.current_scene = 'post_ending_options'

    def special_ending_solidarity_long(self):
        # Jika ada saksi + rekaman + police -> kasus besar
        self.clear_screen()
        self.print_header("ENDING SPESIAL — TRANSFORMASI SEKOLAH")
        content = (
            "Gabungan saksi, rekaman, dan laporan wali menyebabkan investigasi menyeluruh.\n"
            "Sekolah melakukan perubahan kebijakan anti-bullying, pelatihan pembekalan guru, dan pendampingan korban.\n\n"
            "KESIMPULAN: Ketika bukti, solidaritas, dan institusi bekerja sama, perubahan sistemik mungkin terjadi."
        )
        self.print_section("Refleksi", content)
        self.press_enter()
        self.current_scene = 'post_ending_options'

    # -------------------- Post ending menu --------------------
    def post_ending_options(self):
        self.clear_screen()
        self.print_header("EPILOG & PILIHAN LANJUTAN")
        print("Kamu telah sampai di salah satu ending cerita.\nPilih tindakan selanjutnya:")
        choice = self.get_choice([
            "Main lagi dari awal",
            "Lihat ringkasan cerita dan state (debug view)",
            "Keluar"
        ])
        if choice == '1':
            # reset state and restart
            self.state = {k: False for k in self.state}
            self.current_scene = 'prolog'
        elif choice == '2':
            # show debug
            self.clear_screen()
            self.print_header("DEBUG STATE (RINGKASAN)")
            for k, v in self.state.items():
                print(f"{Colors.BRIGHT_CYAN}{k}{Colors.RESET}: {Colors.BRIGHT_YELLOW}{v}{Colors.RESET}")
            self.press_enter()
            self.current_scene = 'post_ending_options'
        else:
            print(f"{Colors.BRIGHT_GREEN}Terima kasih telah memainkan 'BAYANGAN DI KORIDOR'.{Colors.RESET}")
            sys.exit()

    # -------------------- Main Loop --------------------
    def run(self):
        # map scene names to functions
        scene_map = {
            'prolog': self.prolog,
            'scene_1': self.scene_1,
            'scene_2_version_plain': self.scene_2_version_plain,
            'scene_2_version_kasar': self.scene_2_version_kasar,
            'scene_2_version_diam': self.scene_2_version_diam,
            'scene_3_tantangan': self.scene_3_tantangan,
            'scene_3_diam_berbahaya': self.scene_3_diam_berbahaya,
            'scene_3_kebocoran': self.scene_3_kebocoran,
            'scene_4_konfrontasi': self.scene_4_konfrontasi,
            'scene_4_konfrontasi_harder': self.scene_4_konfrontasi_harder,
            'scene_4_konfrontasi_with_witness': self.scene_4_konfrontasi_with_witness,
            'scene_4_pengejaran': self.scene_4_pengejaran,
            'ending_1': self.ending_1,
            'ending_2': self.ending_2,
            'ending_3': self.ending_3,
            'ending_4': self.ending_4,
            'ending_5': self.ending_5,
            'ending_6': self.ending_6,
            'ending_spesial': self.special_ending_solidarity_long,
            'post_ending_options': self.post_ending_options
        }

        # Start loop
        while True:
            # if we've reached an ending but conditions allow special handling:
            if self.current_scene in ('ending_4', 'ending_2', 'ending_5'):
                # If recorded + witness + police, go to special systemic ending
                if self.state.get('recorded') and self.state.get('witness_present') and self.state.get('police_involved'):
                    self.current_scene = 'ending_spesial'

            fn = scene_map.get(self.current_scene)
            if fn:
                fn()
            else:
                # fallback to prolog
                self.current_scene = 'prolog'

# -------------------- Run the Game --------------------
if __name__ == '__main__':
    game = BayanganKoridor()
    try:
        game.run()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.BRIGHT_RED}Permainan dihentikan. Sampai jumpa!{Colors.RESET}")
        sys.exit()
