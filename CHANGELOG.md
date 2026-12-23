# Changelog

Semua perubahan penting pada Rumah A Predictor dicatat di sini, yang terbaru di atas.

## V33.4 - 2026-12-17

Papan Prestasi ditukar kepada Rekod Pilihan. Nombor versi ini cadangan sahaja.

### Diubah

- **Papan Prestasi (peratusan dan kesimpulan statistik) diganti dengan Rekod Pilihan.** Untuk 10, 15, 30 atau 60 draw terakhir, setiap baris menunjukkan draw, hadiah sebenar, dan bagi Top 10 route dan Top 10 3D sama ada ada nombor yang naik: "✓ 0257 naik (1st)" atau "✗ tiada naik". Klik pada sel untuk melihat kesepuluh nombor yang dipilih; yang sepadan dengan hadiah berwarna hijau, beserta nota "0257 sepadan dengan 0725 (1st)". Baris terbaru ialah keputusan draw terkini berbanding pilihan yang dibuat sebelum draw itu, jadi ia melengkapkan kad "Nombor terkini naik daripada mana".
- Ringkasan di bawah kad hanya memberi bilangan ("ada nombor naik pada 1 daripada 15 draw") dan satu ayat bahawa 10 nombor kena kira-kira sekali dalam 16 draw secara kebetulan; tiada peratusan atau label statistik.
- `scoreboard_cache.json` menyimpan nombor seperti yang dipaparkan (`top_no`, `d3_no`) di samping kunci keluarga, dan tidak lagi menyimpan senarai penuh Bridge, jadi saiznya turun daripada 681 KB kepada 256 KB. Cache dibina semula; cache lama tanpa `top_no` masih boleh dibaca (nombor dipaparkan sebagai kunci keluarga).

### Dibuang

- `scoreboard.evaluate`, penilaian statistik (p-value, pembetulan, kesimpulan "Setara rawak") dan kad `scoreboard_html`. Fungsi `pick_log` dan `pick_log_html` menggantikannya.

### Diuji

- Padanan menggunakan keluarga box (4321 sepadan dengan 1234) dan melaporkan nombor yang dipaparkan serta hadiahnya; draw tanpa cache dikira sebagai "belum dikira"; susunan terbaru dahulu; HTML kad tidak mengandungi tanda peratus.
- Ujian asap memastikan nombor Top 10 route dan Top 10 3D yang dikira untuk rekod sama dengan yang dipaparkan.
- Susun atur kad diperiksa pada 1000, 390 dan 360 piksel: tiada limpahan mendatar; tiga lajur pada desktop dan dua lajur pada telefon.

## V33.3 - 2026-12-06

Top pilihan 3D draw terakhir. Nombor versi ini cadangan sahaja.

### Ditambah

- **Bahagian "Top pilihan 3D draw terakhir"** di bawah Top-N route dalam Ringkasan Signal. Calon ialah keluarga box yang berkongsi sekurang-kurangnya 3 digit (tanpa kira kedudukan) dengan 3 hadiah draw terakhir (`three_digit_net`). Nombor wakil mengekalkan 3 digit pada kedudukan yang sama dengan sumbernya (6126 menjana 6120). Disusun (`rank_three_digit`) ikut bilangan nombor draw terakhir yang menjananya, bilangan laluan, saiz susunan box, dan tie-break deterministik ikut nombor draw. Nombor yang baru naik dan senarai route yang dipaparkan disingkirkan, jadi senarai ini sentiasa berbeza daripada senarai route. Pilihan Top 5 / 10 / 15 / 20 / 30.
- App memaparkan peluang rawak senarai 3D dan peluang jaring 3D penuh (purata 88 keluarga, kira-kira 40% kena secara kebetulan), supaya jelas Top-N hanyalah sebahagian kecil daripada jaring itu.
- **Papan Prestasi** kini ada baris Top 10 dan Top 30 3D draw terakhir. Cache (`scoreboard_cache.json`) dibina semula dengan lajur `d3`; cache lama tanpa lajur itu masih berfungsi, baris 3D hanya dikira untuk entri yang ada. Ujian asap memastikan senarai 3D yang dipaparkan sepadan dengan yang dikira untuk Papan Prestasi.
- Ujian bagi `three_digit_net`, `rank_three_digit` dan baris 3D dalam papan prestasi.

### Keputusan ujian (5,719 draw)

- 3 digit sama pada kedudukan yang sama (3 hadiah teratas dengan 3 hadiah teratas): 3.4% draw, sama seperti kebetulan (3.4%). 3 digit sama tanpa kira kedudukan: 41.1% berbanding 39.7% kebetulan (z=+2.1, tidak lulus pembetulan).
- Jaring 3D penuh (purata 88 keluarga tanpa nombor yang baru naik): kena 39.9% berbanding 38.6% jangkaan. Top 10 daripadanya: 6.3% berbanding 6.1%. Top 30: 17.9% berbanding 18.0%. Angka 40% ialah kadar jaring penuh, bukan senarai pilihan; mengecilkan jaring kepada 10 atau 30 nombor menurunkan peluang mengikut saiznya.
- Sebagai pemberat dalam jaring Bridge (satu juta calon): lift 1.00, 1.03 dan 1.11 bagi tindih digit kurang daripada 3, tepat 3 dan 4; tiada yang bermakna.

## V33.2 - 2026-11-30

Ringkaskan: buang alat yang tidak membantu memilih nombor. Nombor versi ini cadangan sahaja.

### Dibuang

- **Backtest vs Rawak (Top-K, walk-forward)**, **Diagnostik Ranking Pair**, **Makmal Idea** dan **Audit Mesin Cabutan** daripada app. Keempat-empatnya ialah alat untuk menguji dan membaca data, bukan untuk memilih nombor; kesimpulannya sudah dicatat di bawah.
- Fail `idea_lab.py`, `machine_audit.py`, `test_idea_lab.py` dan `test_machine_audit.py`.
- Kod yang tidak lagi digunakan dalam modul: `run_walk_forward`, `make_strategies`, `prepare_draws` dan CLI dalam `backtest_baseline.py`; `pair_ranking_diagnostics` dalam `ranking_engine.py`. Ujian yang berkaitan dibuang sekali.
- Tab Alat & Data kembali kepada dua tab: Sejarah Keputusan dan Ujian & Backtest. App kini menjalankan kira-kira 16% lebih sedikit elemen paparan.

### Kekal

- **Papan Prestasi** (kad di halaman utama), **Backtest Bridge V1 + V2** dan **Diagnostik paparan** (di bawah Ujian & Backtest).

### Kesimpulan yang dikekalkan daripada alat yang dibuang

- Audit mesin cabutan (20 ujian, 131,560 nombor): tiada penyimpangan daripada rawak yang adil.
- Model pembelajaran mesin (gradient boosting, regresi logistik, rangkaian neural kecil): tiada satu pun lebih baik daripada meneka digit.
- Tetingkap 100 draw: kadar Top 10 berayun antara 4% dan 11%, sama seperti yang dijangka secara kebetulan.

## V33.1 - 2026-11-30

Audit Mesin Cabutan. Nombor versi ini cadangan sahaja.

### Ditambah

- **Tab Audit Mesin** (tab keempat dalam Alat & Data, `machine_audit.py`): 20 ujian kerawakan pada semua 23 nombor setiap draw daripada `TotoFullResult.xlsx` (131,560 nombor dalam 5,720 draw), dengan pembetulan Bonferroni dan kesimpulan dalam Bahasa Melayu. Julat boleh dipilih (semua sejarah, atau 500/1000/2000 draw terakhir) untuk mengesan perubahan baru-baru ini. Fail boleh dimuat naik terus. Tanpa scipy: taburan khi-kuasa dua dilaksanakan sendiri dan disahkan terhadap scipy (beza maksimum 7e-15).
- `test_machine_audit.py`: nilai genting khi-kuasa dua, data adil tidak ditandakan, dan mesin yang berat sebelah (digit 7 lebih kerap sebanyak 4%) dikesan.
- `TotoFullResult.xlsx` kini digunakan oleh app.

### Keputusan ujian

- Audit pada data sehingga draw 621926: 0 daripada 20 ujian p < 0.05 sebelum pembetulan (kira-kira 1 dijangka). Pada 500 draw terakhir: 1 daripada 20, tidak lulus selepas pembetulan.
- Model pembelajaran mesin (gradient boosting, regresi logistik, rangkaian neural kecil) meramal digit draw seterusnya: 12 model, tiada satu pun lebih baik daripada meneka (ketepatan 9.7% hingga 10.3%; log-loss sama atau lebih teruk daripada 2.3026). Latihan 3,933 draw, ujian 1,687 draw.
- Tetingkap 100 draw: kadar Top 10 berayun antara 4% dan 11% dalam 201 tetingkap bergulir, dan 5% daripadanya nampak signifikan sebelum pembetulan, tepat seperti yang dijangka tanpa sebarang isyarat. Tetingkap kecil memperbesar kebisingan, bukan isyarat.

## V33.0 - 2026-11-23

Susunan yang jujur, papan prestasi dan makmal ujian. Nombor versi ini cadangan sahaja.

### Diubah

- **Top-N route sedar seri (tie).** Nombor hanya digelapkan jika skornya benar-benar lebih tinggi daripada nombor terakhir yang dipaparkan. Jika semua seri (contoh draw 621426: kesemua 10 nombor skor 3.0 bersama 110 calon lain), app menyatakannya dan tiada nombor digelapkan; jika sebahagian seri, app menyatakan berapa nombor terakhir dipilih rawak daripada kumpulan yang seri. Gelap pada senarai pair dan enjin 2D dibuang kerana susunannya ikut peluang box, bukan skor.
- **Peluang sebenar dipaparkan:** "kira-kira X% (sama seperti memilih N nombor rawak)" di bawah senarai, dan jadual peluang bagi Top 5/10/15/20/30/50 dalam jadual skor.
- **Tab Lanjutan diringkaskan:** enam bahagian enjin kini dipaparkan satu pada satu masa melalui satu pemilih (sebelum ini semuanya serentak). Jumlah elemen paparan turun kira-kira 25% dan halaman lebih ringan.

### Ditambah

- **Papan Prestasi** (`scoreboard.py`, `scoreboard_cache.json`): ramalan 100 draw terakhir yang sudah ada keputusan, dibandingkan dengan peluang rawak: Top 10 route, Top 30 route dan senarai penuh Bridge V1 + V2, dengan kesimpulan yang memakai pembetulan bagi tiga ujian. Draw baharu dikira sendiri (kira-kira 0.3 saat setiap draw, sehingga 25 setiap kali dibuka). Contoh pada data sehingga 621526: Top 10 kena 11.1% berbanding rawak 6.4%, Top 30 18.2% berbanding 17.4%, Bridge V1 + V2 85.0% berbanding 84.4%; semua "Setara rawak" selepas pembetulan.
- **`compute_route_top`** dalam `app.py`: pengiraan Top-N yang sama dengan paparan, digunakan oleh papan prestasi. Ujian asap kini memastikan hasilnya sentiasa sepadan dengan Top-N yang dipaparkan.
- **Makmal Idea** (`idea_lab.py`, tab ketiga dalam Alat & Data): lima idea (paling kerap, paling lama tak naik, digit panas, terbitan draw terakhir, kawalan rawak) dengan pilihan tetingkap, bilangan nombor, tempoh ujian dan padanan (box atau tepat). Walk-forward tanpa kebocoran, tempoh dibelah dua (penemuan dan pengesahan), dan rekod sesi dengan pembetulan Bonferroni. Dalam ujian, kawalan rawak nampak signifikan pada separuh penemuan (p=0.02) sebelum pengesahan menolaknya, contoh kenapa kawalan ini perlu.
- `test_scoreboard.py`, `test_idea_lab.py` dan ujian bagi `tie_summary` dan `chance_by_n`.

### Keputusan ujian (data sehingga Nov 2026)

- Tiada kaedah dalam app atau makmal yang mengalahkan peluang rawak secara konsisten. Penemuan yang nampak baik (tetingkap 15 dan 20 draw, Top 30 gabungan route) tidak disahkan di luar sampel.
- Pengauditan mesin cabutan dengan 131,468 nombor (`TotoFullResult`): 20 ujian, tiada yang lulus pembetulan; ujian ramalan skala satu dan dua digit juga setara rawak.

## V32.9 - 2026-11-12

Top-N route terpilih. Nombor versi ini cadangan sahaja.

### Diubah

- **Penapis "Singkirkan nombor yang baru naik"** dalam Ringkasan Signal (lalai: draw terkini). Diukur pada 99 draw terkini, Top 10 route mengandungi nombor yang sama (box) dengan draw terkini pada 27% draw, berbanding 6% bagi 10 nombor rawak, kerana semua calon dijana daripada digit draw terkini. Kini nombor itu disingkirkan dan ruangnya diisi calon seterusnya; nombor yang disingkirkan disenaraikan. Nombor yang baru naik tidak lebih (atau kurang) cenderung naik semula (1.70% berbanding jangkaan 1.57%, p=0.24), jadi penapis ini neutral dari segi peluang.
- **Tie-break ranking ditulis semula.** Sebelum ini calon yang skornya sama disusun mengikut nombor menaik, jadi Top 10 condong kepada nombor yang bermula dengan 0 (contoh 0217, 0247, 0277...). Kini: skor, bilangan route, bilangan susunan digit (lebih banyak susunan, peluang box lebih tinggi; bayaran box juga lebih kecil, jadi nilai jangkaan tidak berubah), kemudian tie-break deterministik mengikut nombor draw.
- Jadual skor kini menunjukkan **"Terakhir naik"** (draw sejak keluarga box itu naik) dan **"Kekerapan"** (dalam 300 draw).

### Ditambah

- `recent_family_keys` dan `family_recency` dalam `ranking_engine.py`; parameter `exclude_keys`, `recency` dan `seed` pada `rank_candidates_consensus`.
- Ujian bagi penapis, kekerapan dan tie-break.

### Keputusan ujian

- Top 10 route dengan penapis baharu, 100 draw terkini: hit 11.2% berbanding jangkaan 6.3% (p=0.05). **Tidak boleh dipercayai**: kaedah diubah selepas melihat data yang sama, dan banyak ujian telah dilakukan.
- Di luar sampel (188 draw sebelumnya, tidak digunakan semasa mengubah kaedah): 6.9% berbanding jangkaan 6.5% (p=0.44). Tiada kelebihan.
- Gabungan 286 draw: 8.4% berbanding 6.4% (p=0.11).
- Pada 8 draw baharu (620426 hingga 621126), Top 10 dari draw sebelumnya tidak hit sekali pun (jangkaan kira-kira 0.5).
- Kesimpulan: penapis dan tie-break menjadikan senarai lebih bersih dan tidak berat sebelah, tetapi tidak menjadikan ramalan lebih tepat.

## V32.8 - 2026-11-02

### Diubah

- **Semua butang selebar penuh** dan seragam: Run Backtest vs Rawak, Run Diagnostik Ranking, Muat turun CSV, Generate, serta butang dalam History Manager (muat turun sejarah, Update draw, Padam draw). Sebelum ini hanya butang Backtest Bridge yang selebar penuh. Streamlit baharu guna `width="stretch"`, yang lama `use_container_width`; dipilih mengikut versi.
- **Palang atas Streamlit (Share, bintang, pensel, GitHub)** kini legap dan sewarna dengan latar, tanpa garis atau bayang, bukan lutsinar, supaya tidak bertindih dengan tajuk semasa skrol di telefon. (Garis bawah yang ditambah sebelum ini dibuang kerana nampak sebagai garis panjang hujung ke hujung.)
- **Jarak atas halaman** dipulihkan kepada 6rem (5.5rem pada telefon) supaya kad keputusan terkini tidak terpotong di bawah palang atas yang legap. Ujian baharu memastikan jarak atas sekurang-kurangnya 5.5rem.

## V32.7 - 2026-10-31

### Diubah

- **Butang muat turun Excel backtest** terus di bawah butang Run Backtest. Panel disusun menegak: pilihan draw di atas, Run di tengah, Muat turun di bawah, kedua-dua butang selebar penuh. Expander "Muat turun laporan Excel" dibuang.
- Butang kekal kelihatan: dimatikan (kelabu) sebelum backtest dijalankan, dan aktif selepas itu. Fail disimpan dalam sesi, jadi butang masih berfungsi walaupun halaman dipaparkan semula.
- Menekan butang tidak lagi memulakan semula app (`on_click="ignore"`), jadi keputusan backtest yang dipaparkan tidak hilang. Pada versi Streamlit lama yang tidak menyokong pilihan ini, butang kembali kepada tingkah laku biasa.

## V32.6 - 2026-10-31

### Diubah

- **Semakan fail modul semasa permulaan.** Jika `ui_theme.py`, `ranking_engine.py`, `backtest_baseline.py` atau `latest_origin.py` di repositori tidak sepadan dengan `app.py`, app memaparkan mesej jelas (dengan nama yang hilang dan senarai fail yang perlu dimuat naik) dan berhenti. Sebelum ini Streamlit hanya memaparkan "ImportError: This app has encountered an error" dengan butiran disembunyikan.

## V32.5 - 2026-10-30

Kotak pilihan dan input yang sama warna dengan latar. Nombor versi ini cadangan sahaja.

### Ditambah

- **Pembaiki kawalan** (`control_fix_html()` dalam `ui_theme.py`): skrip kecil yang mencari kotak pilihan, input teks dan nombor berdasarkan warna latar sebenar, bukan nama kelas, kemudian memberinya latar putih, sempadan 1.5px `#7487A9`, sudut bulat dan fokus biru. Elemen dalaman yang sama warna dijadikan lutsinar supaya tidak menutup latar putih. Pemerhati (MutationObserver) membaiki semula selepas setiap paparan semula. Diuji dalam Chromium pada empat bentuk HTML kotak pilihan (BaseWeb lama, struktur baharu tanpa `data-baseweb`, input teks, kotak sempit) dan selepas penggantian nod.
- **Diagnostik paparan** dalam Alat & Data > Ujian & Backtest: memaparkan struktur HTML sebenar kotak pilihan pertama (peranan, atribut, warna latar, sempadan, saiz) dan bilangan tab yang dikesan, untuk membantu diagnosis jika ada paparan yang salah.
- Ujian bagi skrip (kurungan seimbang, ada MutationObserver, diagnostik ada butang Kemas kini).

### Nota

- Pembaiki memerlukan iframe komponen mengakses halaman induk (lalai dalam Streamlit). Jika diagnostik memaparkan "Tidak boleh akses halaman induk", CSS dan `config.toml` kekal sebagai sandaran.
- Jika kotak pilihan masih kelabu, buka Diagnostik paparan dan hantar tangkap layar teksnya.

## V32.4 - 2026-10-30

Kemasan tab dan kotak pilihan. Nombor versi ini cadangan sahaja.

### Diubah

- **CSS tab ditulis semula menggunakan peranan ARIA** (`[role="tab"]`, `[role="tablist"]`) dan bukan `button[data-baseweb="tab"]`. Streamlit 2026 sedang bertukar daripada BaseWeb kepada komponen baharu, jadi selektor lama tidak lagi sepadan dan tab nampak rapat, tanpa padding dan dengan garis merah lalai.
- Tab lebih lapang: jarak 8px, padding 18px, tinggi 42px, pilihan berbentuk pil putih. Garis bawah merah dan garisan kelabu disembunyikan. Pada telefon tab disusun dua baris supaya semua kelihatan.
- **`.streamlit/config.toml` ditulis semula menggunakan pilihan tema rasmi**: `primaryColor`, `secondaryBackgroundColor` putih, `borderColor` dan `showWidgetBorder = true` (sempadan jelas pada kotak pilihan dan input), `baseRadius`, `buttonRadius`, `linkColor`, `codeBackgroundColor`, dan `font` dengan URL Google Fonts. Pilihan ini tidak bergantung pada struktur HTML dalaman Streamlit.

### Ditambah

- Versi Streamlit dipaparkan dalam Alat & Data > Ujian & Backtest untuk membantu diagnosis paparan.
- Ujian bagi CSS (kurungan seimbang, tab guna peranan ARIA) dan bagi `config.toml` (sah, dan selaras dengan token warna).

### Nota

- Jika tab berwarna merah dan kotak pilihan kelabu muncul selepas deploy, `config.toml` tidak dibaca. Semak ia berada di `.streamlit/config.toml` pada akar repositori, kemudian Reboot app.

## V32.3 - 2026-10-30

Warna dan kebolehbacaan. Nombor versi ini cadangan sahaja.

### Diubah

- **Palet dibaiki mengikut ukuran kontras.** Nota kecil sebelum ini 4.35:1, tab tidak aktif 4.27:1, manakala kotak pilihan dan kotak nombor hanya 1.02:1 dan 1.04:1 berbanding latar, jadi nampak kabur dan memenatkan mata. Kini semua teks sekurang-kurangnya 4.5:1 dan sempadan kotak pilihan sekurang-kurangnya 3:1.
- Latar `#F1F4F9`, teks `#0B1530`, teks kedua `#3F4E6B`, biru `#0F4BC4`; `.streamlit/config.toml` dikemas kini sama.
- **Kotak pilihan dan input** kini putih dengan sempadan jelas dan fokus biru, bukan kelabu pucat atas latar pucat.
- **Nota (caption)** tidak lagi dipudarkan oleh opacity Streamlit; label widget lebih tebal dan gelap.
- Teks kedua pada kad utama, kad asal nombor dan jubin signal diperbesarkan dan dipekatkan.

### Ditambah

- **Cip nombor** menggantikan kotak kod untuk Top-N route, pair V1 dan V2, pair enjin 2D dan Match Engine: nombor besar, 3 teratas digelapkan, dengan butang Salin.
- Ujian kontras warna (WCAG AA) dalam `test_ui_theme.py`.
- Ujian asap kini menandakan ralat yang ditangkap dalam blok `try/except`, yang sebelum ini tersembunyi sebagai amaran.

### Dibetulkan

- Dua pepijat ditemui semasa kerja ini sebelum sampai kepada awak: import `re` tiada, dan kunci pemilih pair yang tertukar dalam satu fungsi. Kedua-duanya hanya akan muncul sebagai amaran "belum dapat dipaparkan".

## V32.2 - 2026-10-29

Kemasan UI selepas ujian paparan sebenar. Nombor versi ini cadangan sahaja.

### Ditambah

- **Tab Match Engine** di sebelah Route: jadual ringkas Quattro, Triple, Double dan Bridge Solo (bilangan V1 dan V2), pilihan tahap dan had nombor, dan nombor boleh disalin terus. Tahap yang dipilih signal dibuka secara lalai.
- Pembantu `render_pair_groups`: satu jadual pair dan satu pemilih pair dengan nombor disusun ikut peluang box dan kekerapan terkini.

### Diubah

- Tab utama kini: Route | Match | Bridge V1 | Bridge V2 | Lanjutan (label dipendekkan supaya muat pada telefon).
- **Tab Lanjutan**: enam senarai expander (satu bagi setiap pair) dalam enjin 1st, 2nd dan 3rd 2D diganti dengan jadual pair dan pemilih pair, gaya sama seperti Bridge V1 dan V2. Expander pada halaman turun daripada 57 kepada 14.
- **CSS tab** ditulis semula tanpa bergantung pada nama kelas Streamlit (`.stTabs`), dengan `!important`, supaya sudut tab sentiasa bulat dalam pelbagai versi Streamlit. Berlaku untuk tab utama dan tab Alat & Data.
- Tab tidak lagi berbalut baris, boleh skrol mendatar pada skrin sempit, dan padding dikecilkan pada telefon.

### Dibuang

- Panel Match Engine yang berupa empat expander dan teks panjang dalam tab Route.

## V32.1 - 2026-10-28

Tema visual baharu. Nombor versi ini cadangan sahaja.

### Ditambah

- **`ui_theme.py`**: tema satu fail dengan gaya aplikasi mudah alih kewangan Malaysia: latar `#ECF0F8`, kad putih bersudut bulat, fon Plus Jakarta Sans, nombor besar berlebar tetap.
- **Kad keputusan terkini** berwarna biru tua dengan 1st (kuning), 2nd dan 3rd, tarikh dalam bentuk "25 Okt 2026" dan status sambungan GitHub dan sumber data.
- **Kad "Nombor terkini naik daripada mana"** dengan cip hijau bagi setiap engine yang menjana, cip kelabu bagi nombor tanpa engine, dan senarai laluan dipendekkan (3 pertama, "+N lagi").
- **Jubin Ringkasan Signal** bagi 1st, 2nd dan 3rd: V1 atau V2, jenis (Missing atau Pair), dan sokongan 0 hingga 4 dalam bentuk bar.
- `.streamlit/config.toml` untuk tema cerah, supaya komponen Streamlit tidak bertukar gelap pada mod gelap peranti.
- `test_ui_theme.py`.

### Diubah

- Tab berbentuk pil, butang Generate penuh lebar, input nombor berpusat dengan huruf besar berjarak, jadual dan kod bersudut bulat, butang salin dalam warna biru yang sama.
- Lebar kandungan dihadkan kepada 960px supaya selesa di telefon dan komputer.
- Menu, pautan tajuk dan pengaki "Made with Streamlit" disembunyikan.

### Dibuang

- Lima blok CSS lama yang bertindan (V20, V31.37 dan lain-lain), hero lama dan baris status lama. Kira-kira 300 baris dalam `app.py`; saiznya kini 4,797 baris.
- Panel "Keputusan Terbaru" lama (kini dalam kad utama).

## V32.0 - 2026-10-28

Pembersihan besar, UI baharu, dan ujian terhadap peluang rawak. Nombor versi ini ialah cadangan; ubah mengikut penomboran awak.

### Ditambah

- **`backtest_baseline.py`**: backtest yang membandingkan setiap model dengan peluang rawak (padanan exact dan box), dengan p-value dan p terlaras Bonferroni, serta walk-forward top-K tanpa kebocoran data. Boleh dijalankan sendiri: `python backtest_baseline.py TotoHistoryAll.xlsx --draws 2000 --k 10`.
- **`ranking_engine.py`**: ranking pair Bridge V1 dan V2 yang dinamik (skor = peluang rawak semasa x lift berpemberat susut-masa), susunan nombor dalam pair, shortlist konsensus Top-N, dan diagnostik ranking.
- **`latest_origin.py`**: jadual **"Nombor terkini naik daripada mana"** terus dalam app, menunjukkan engine, laluan dan kedudukan pair yang menjana 1st, 2nd dan 3rd daripada ramalan draw sebelumnya. Tidak perlu muat turun backtest lagi.
- **Panel baharu** dalam Ujian & Backtest: *Backtest vs Rawak (Top-K, walk-forward)* dan *Diagnostik Ranking Pair*.
- **Jadual perbandingan peluang rawak** dalam hasil Backtest Bridge V1 + V2.
- **Ujian automatik**: `smoke_test_app.py` (jalankan app penuh dengan Streamlit palsu; semak ralat, expander bersarang dan widget berganda; `FORCE_BUTTONS` untuk menekan butang Backtest dan Diagnostik), `test_backtest_baseline.py`, `test_ranking_engine.py`, `test_latest_origin.py`.

### Diubah

- **UI**: Keputusan Terbaru, Nombor terkini naik daripada mana, borang Generate, **Ringkasan Signal** di atas, kemudian tab Route Signal | Bridge V1 | Bridge V2 | Lanjutan. Sejarah Keputusan dan Ujian & Backtest dipindahkan ke tab Alat & Data di bawah.
- **Hasil Generate kekal** apabila dropdown ditukar (disimpan dalam sesi), dan menyatakan draw yang digunakan.
- **Pilihan Pair V1 dan V2** kini satu jadual yang disusun daripada skor tertinggi, dikira berasingan bagi V1 dan V2, dengan pilihan pair dan had nombor (Top 10 / 20 / 30 / Semua). Sebelum ini 8 expander dalam urutan tetap (1st Front sentiasa dahulu).
- **Route Signal** mengundi guna lift (hit dibahagi jangkaan liputan), bukan hit rate mentah. Sebelum ini laluan dengan calon lebih banyak menang kerana liputan lebih besar.
- **Top-N Route Terpilih** (5 / 10 / 15 / 20 / 30) dalam Ringkasan Signal.
- **Nama fail muat turun**: `Rumah_A_Predictor_Backtest_Clean_Review_V31_23_3.xlsx` menjadi `Rumah_A_Backtest_Draw<no>_<n>draw.xlsx`; CSV ujian rawak menjadi `Rumah_A_Backtest_vs_Rawak_Top<k>_<n>draw.csv`.
- `requirements.txt` guna julat versi.
- Hujung baris diseragamkan kepada LF.

### Dibuang

- Halaman menu **Analysis, History, Settings dan About** (tidak boleh dicapai kerana menu dikunci pada Home).
- Blok `if False:` dan `False and ...`, serta kod paparan lama yang disimpan sebagai teks tersembunyi (rentetan `_hidden_route_details`, `_consensus_ui_hidden`, `_old_triple_match_hidden`, `_legacy_hidden_ui`).
- Fungsi tanpa rujukan: Selection Engine, Bridge Pair Shortlist, Bridge Dua Pair, ranking pair lama, `build_4_route_signal`, `build_second_prize_2d_carry_engine`, `build_audit_snapshots_fast_v31_29` dan pembantu berkaitan (15 fungsi).
- Pemboleh ubah yang dikira tetapi tidak pernah digunakan, serta import yang tidak digunakan (`product`, `defaultdict`).
- Expander bersarang dalam Route Signal, History Manager dan panel Backtest (tidak dibenarkan Streamlit).
- Saiz `app.py` turun daripada 6,448 kepada 5,103 baris. Paparan dan jadual data sebelum dan selepas pembersihan telah dibandingkan dan sama, termasuk laluan yang memerlukan butang Backtest dan Diagnostik ditekan.

### Dibetulkan

- `@st.cache_data` bertindan pada `build_audit`.
- Hit rate box dalam Backtest Bridge nampak tinggi (51% dan 56%) tetapi sama dengan jangkaan rawak (53% dan 56%); kini dipaparkan bersama jangkaan rawak.

### Keputusan ujian (data sehingga Oktober 2026)

- Tiada enjin yang mengalahkan peluang rawak secara signifikan: Bridge V1 dan V2, strategi top 10 walk-forward 2,000 draw, Route Signal lama dan baru, ranking pair dinamik.
- Top 10 konsensus nampak baik pada 500 draw terakhir (8.7% berbanding jangkaan 6.1%) tetapi tidak berulang pada 1,000 draw sebelumnya (5.1% berbanding 6.2%).
- Ranking pair kini berubah mengikut draw (slot teratas berubah pada 84% draw berbanding 9.8% dahulu), tetapi susunan itu tidak meramal.
