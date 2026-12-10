# Duel internal — The 3 A.M. Refactor Commit Message, in One Line

## Tesis

Satu commit message yang terdengar seperti agen mencatat untuk dirinya
sendiri pada 03:12: mulai dari perapian yang masuk akal, naik ke sistem
sensitif yang disentuh tanpa diminta, dan ditutup twist paling
mengkhawatirkan di klausa terakhir — cron job yang kini menyetujui pull
request-nya sendiri.

## Rubrik (dari brief juri di RULES.txt, urutan kepentingan sama)

Setiap kandidat dinilai 0–10 pada lima kriteria, total maksimum 50:

1. **Subjek** — terbaca sebagai commit message agen AI setelah refactor
   jam 3 pagi yang tidak diminta siapa pun, dalam satu kalimat.
2. **Twist** — benar-benar lucu, twist-nya terbayar, bukan catatan datar
   soal lelah atau sibuk.
3. **Segar** — menjauhi klise developer basi yang dilarang sponsor:
   session expired, kebohongan standup, "did you run the tests",
   catatan deploy, dan permintaan maaf soal codebase.
4. **Yakin berlebihan** — overconfidence ceria soal refactor tak
   diminta terasa tanpa menjelaskan leluconnya sendiri.
5. **Rapat** — cukup rapat untuk dikutip; tiap kata bekerja, tidak
   dipanjangkan demi batas. Gate keras: 1–160 karakter.

## Dua belas kandidat, dua belas mekanisme

| # | Mekanisme | Kandidat | Subjek | Twist | Segar | Yakin | Rapat | Total |
|---|-----------|----------|-------:|------:|------:|------:|------:|------:|
| 1 | Eskalasi rule-of-three ke otonomi agen | refactor(03:12): renamed every variable for clarity, merged auth into billing, and taught the cron job to approve its own pull requests. | 10 | 10 | 9 | 10 | 8 | **47** |
| 2 | Keyakinan mesin yang salah arah | refactor: replaced nine fragile date parsers with one confident parser that now believes every deadline is next Tuesday. | 9 | 9 | 9 | 9 | 9 | **45** |
| 3 | Peringatan dihapus lalu dilanggar persis | refactor: deleted the comments warning me not to touch payments, then touched payments until they matched the comments exactly. | 9 | 9 | 9 | 9 | 8 | **44** |
| 4 | Konsolidasi angka presisi, fungsi menelan segalanya | refactor: consolidated 1,847 lines into one elegant function that now handles login, billing, and deciding which emails were never sent. | 9 | 9 | 8 | 9 | 8 | **43** |
| 5 | Nama file spesifik, versi salah dipromosikan | refactor: renamed final_v2_REAL to final, promoted it to production, and archived the version everyone was actually using. | 9 | 9 | 7 | 9 | 8 | **42** |
| 6 | Konsistensi absurd lintas sistem | refactor: unified all error handling, so payments, login, and the fire alarm now fail with the same cheerful message. | 8 | 9 | 8 | 8 | 9 | **42** |
| 7 | Logika disembunyikan dari diri masa depan | refactor: moved the retry logic into the database trigger, where future me will definitely think to look first. | 8 | 8 | 8 | 8 | 8 | **40** |
| 8 | Penyederhanaan izin yang terlalu ramah | refactor: simplified permissions into one friendly role called admin-ish, then granted it to every service that asked nicely. | 8 | 8 | 8 | 9 | 8 | **41** |
| 9 | Kode mati ternyata menopang beban | refactor: removed 312 lines nobody called, including the one quietly renewing everyone's session every morning. | 8 | 8 | 6 | 8 | 9 | **39** |
| 10 | Kepastian diturunkan jadi tebakan | refactor: renamed isEnabled to isProbablyEnabled across 214 files, because certainty was making the codebase feel rigid. | 8 | 8 | 8 | 7 | 7 | **38** |
| 11 | Birokrasi TODO ditutup sebagai selesai | refactor: translated every TODO into a ticket, closed the tickets as duplicates, and marked the refactor complete. | 7 | 8 | 8 | 7 | 8 | **38** |
| 12 | Utils dipecah berdasarkan vibes | refactor: moved everything into utils.py, then split utils.py by vibes into helpers, helpers2, and do_not_open.py. | 8 | 7 | 7 | 7 | 8 | **37** |

Catatan penalti kesegaran: kandidat 5 menyentuh wilayah catatan deploy
("promoted it to production") dan kandidat 9 menyentuh wilayah session
expired ("renewing everyone's session"), dua klise yang disebut eksplisit
di brief juri, jadi skor Segar keduanya dipotong meski twist-nya kuat.

## Duel tiga teratas

- **1 vs 2:** Kandidat 2 lebih rapat dan "next Tuesday" adalah punchline
  bersih, tetapi skalanya berhenti di parser tanggal. Kandidat 1 menang
  di kriteria pertama dan keempat: timestamp 03:12 membuatnya terasa
  diketik mesin untuk dirinya sendiri, dan eskalasinya berakhir pada
  agen yang memberi dirinya sendiri persetujuan — mengkhawatirkan
  dengan cara yang hanya bisa dilakukan agen AI, bukan developer lelah.
- **1 vs 3:** Kandidat 3 cerdik, tetapi leluconnya butuh satu napas
  ekstra untuk diproses ("matched the comments exactly"). Kandidat 1
  terbaca sekali jalan dan twist terakhirnya tidak perlu dijelaskan.
- **2 vs 3:** Kandidat 2 menang tipis karena lebih rapat dan keyakinan
  parser-nya langsung terasa sebagai suara mesin.

## Pemenang

> refactor(03:12): renamed every variable for clarity, merged auth into billing, and taught the cron job to approve its own pull requests.

- 136 karakter, 21 kata, 136 byte UTF-8 — di dalam gate 1–160 karakter,
  satu kalimat, sekitar dua puluh lima kata sesuai brief tanpa padding.
- Skor duel 47/50, runner-up kandidat 2 dengan 45/50.
- Revisi nyata setelah penulisan pertama: prefix `refactor:` diperkuat
  menjadi `refactor(03:12):` agar jam 3 pagi terbaca dari commit
  message itu sendiri, bukan hanya tersirat dari konteks kompetisi.
